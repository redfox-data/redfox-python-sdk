"""微博平台 API 端点"""

from typing import Optional, Dict, Any


class WeiboAPI:
    """
    微博平台 API 集合

    包含微博账号搜索、微博内容详情、用户详情、关键词搜索作品、热搜等接口。
    """

    def __init__(self, client):
        self._client = client

    def search_works(
        self,
        keyword: str,
        search_type: str = "61",
        page: str = "1",
        ext_param: str = None,
        source: str = "微博关键词搜索作品-SDK",
    ) -> dict:
        """
        微博关键词搜索作品

        :param keyword: 搜索关键词（必填）
        :param search_type: 搜索类别：1=综合，3=搜索账号，60=热门，61=实时博文
        :param page: 页码（必填）
        :param ext_param: 认证类别："3"=机构认证，"2"=个人认证，"0"=普通用户；
                          不传则为搜索博文
        :return: 搜索结果字典
        """
        data: Dict[str, Any] = {
            "searchType": str(search_type),
            "page": str(page),
            "keyword": keyword,
        }
        if ext_param is not None:
            data["extParam"] = ext_param
        return self._client.post(
            "/story/api/weibo/ability/searchWork", data=data, source=source
        )

    def get_hot_search(self, source: str = "微博热搜-SDK") -> dict:
        """
        微博热搜

        :return: 热搜列表字典，包含 list/cursor/hasMore/updateTime
        """
        return self._client.post(
            "/story/api/weibo/ability/hotSearch", data={}, source=source
        )

    def search_users(self, keyword: str, page: int = 1, source: str = "微博账号搜索-SDK") -> dict:
        """
        微博账号搜索

        :param keyword: 搜索关键词（必填）
        :param page: 分页，第一页传 1
        :return: 账号列表
        """
        return self._client.post(
            "/story/api/weibo/ability/accountSearch",
            data={"keyword": keyword, "page": page},
            source=source,
        )

    def get_work(self, opus_id: str, source: str = "获取微博内容详情-SDK") -> dict:
        """
        微博内容详情

        :param opus_id: 作品 ID（必填）
        :return: 微博详情字典
        """
        return self._client.post(
            "/story/api/weibo/ability/opusDetail",
            data={"opusId": opus_id},
            source=source,
        )

    def get_user(self, user_id: str, source: str = "获取微博用户详情-SDK") -> dict:
        """
        微博用户详情

        :param user_id: 用户 userId（必填）
        :return: 用户详情字典
        """
        return self._client.post(
            "/story/api/weibo/ability/userDetail",
            data={"userId": user_id},
            source=source,
        )

    # ─── 广域库（更大覆盖范围） ──────────────────────────────

    def search_users_wide(
        self,
        account_name: str,
        page: int = 1,
        page_size: int = 20,
        source: str = "微博账号搜索（广域库）-SDK",
    ) -> dict:
        """
        微博账号搜索（广域库）

        通过微博账号名称短语匹配搜索账号，支持分页。

        :param account_name: 微博账号名称（必填，模糊搜索关键词）
        :param page: 页码，从 1 开始，默认 1
        :param page_size: 每页条数，默认 20，最大 50
        :return: 搜索结果字典，包含 total/page/pageSize/list；
            list 元素含 uid（可用于 queryWorkList 查询作品）/nickname/fansNum 等
        """
        data: Dict[str, Any] = {
            "accountName": account_name,
            "page": page,
            "pageSize": page_size,
        }
        return self._client.post("/story/api/wbAllData/searchUser", data=data, source=source)

    def get_user_works_wide(
        self,
        uid: str,
        page: int = 1,
        size: int = 20,
        source: str = "微博按账号获取内容列表（广域库）-SDK",
    ) -> dict:
        """
        微博按账号获取内容列表（广域库）

        通过微博用户 UID 精准匹配查询该账号的作品列表，按发布时间倒序。

        :param uid: 微博用户 UID（必填，精准匹配），可从 search_users_wide 结果获取
        :param page: 页码，从 1 开始，默认 1
        :param size: 每页条数，默认 20，最大 50
        :return: 内容列表字典，包含 total/page/size/list；
            list 元素含 opusId（可用于 queryWorkDetail 查询正文）/text/publishTime 等
        """
        data: Dict[str, Any] = {"uid": uid, "page": page, "size": size}
        return self._client.post("/story/api/wbAllData/queryWorkList", data=data, source=source)

    def get_work_wide(self, opus_id: str, source: str = "微博按内容获取正文详情（广域库）-SDK") -> dict:
        """
        微博按内容获取正文详情（广域库）

        通过作品 ID 精确匹配查询单条内容详情。

        :param opus_id: 作品 ID（必填，即源字段 mid，列表接口返回的 opusId）
        :return: 微博详情字典，包含 uid/opusId/mblogid/opusUrl/text/publishTime 等
        """
        return self._client.post(
            "/story/api/wbAllData/queryWorkDetail", data={"opusId": opus_id}, source=source
        )

    def search_works_wide(
        self,
        keyword: str,
        exact_match: bool = None,
        page: int = 1,
        size: int = 20,
        sort: str = None,
        source: str = "微博按关键词搜索内容（广域库）-SDK",
    ) -> dict:
        """
        微博按关键词搜索内容（广域库）

        通过关键词匹配博文内容与作者昵称，按指定方式排序，支持模糊/精准匹配。

        :param keyword: 搜索关键词（必填，匹配博文内容、作者昵称）
        :param exact_match: 是否精准匹配（默认 false）：false 模糊匹配，
            true 关键词作为完整短语必须包含在博文内容或作者昵称中
        :param page: 页码，从 1 开始，默认 1
        :param size: 每页条数，默认 20，最大 50
        :param sort: 排序方式：综合（默认）/最新/最多点赞/最多评论/最多转发
        :return: 搜索结果字典，包含 total/page/size/list；
            list 元素含 opusId/text/nickname/publishTime 等
        """
        data: Dict[str, Any] = {"keyword": keyword, "page": page, "size": size}
        if exact_match is not None:
            data["exactMatch"] = exact_match
        if sort is not None:
            data["sort"] = sort
        return self._client.post("/story/api/wbAllData/searchWork", data=data, source=source)
