"""豆包视频生成 API 端点（Seedance 2.0）"""

from typing import Optional, Dict, Any, List


class DoubaoVideoAPI:
    """
    豆包视频生成 API 集合（Seedance 2.0）

    包含视频生成任务提交与结果查询接口。
    """

    def __init__(self, client):
        self._client = client

    def submit(
        self,
        content: List[Dict[str, Any]],
        model: str = None,
        resolution: str = "720p",
        ratio: str = "adaptive",
        duration: int = 5,
        seed: int = -1,
        watermark: bool = False,
        generate_audio: bool = True,
        return_last_frame: bool = False,
        source: str = "豆包 Seedance 2.0 视频生成-SDK",
    ) -> dict:
        """
        提交视频生成任务（Seedance 2.0）

        content 是一个列表，每个元素是一个字典，支持以下 type：
        - text: {"type": "text", "text": "描述文字"}
        - image_url: {"type": "image_url", "imageUrl": "图片URL", "imageRole": "first_frame/reference_image"}
        - video_url: {"type": "video_url", "videoUrl": "视频URL", "videoRole": "reference_video"}
        - audio_url: {"type": "audio_url", "audioUrl": "音频URL", "audioRole": "reference_audio"}

        :param content: 输入内容列表（必填），每项包含 type 及对应字段
        :param model: 模型名称，如 "doubao-seedance-2-0-260128"
        :param resolution: 视频分辨率：480p/720p/1080p（Seedance 2.0 fast 不支持 1080p）
        :param ratio: 宽高比：adaptive/16:9/4:3/1:1/3:4/9:16/21:9
        :param duration: 视频时长（秒），[4,15] 或 -1（智能）
        :param seed: 随机种子，-1 为随机，范围 [-1, 2^32-1]
        :param watermark: 是否添加水印
        :param generate_audio: 是否生成同步音频（仅 Seedance 2.0 系列）
        :param return_last_frame: 是否返回尾帧图像（用于连续视频生成）
        :return: 含 taskId 的字典
        """
        data: Dict[str, Any] = {
            "content": content,
            "resolution": resolution,
            "ratio": ratio,
            "duration": duration,
            "seed": seed,
            "watermark": watermark,
            "generateAudio": generate_audio,
            "returnLastFrame": return_last_frame,
        }
        if model is not None:
            data["model"] = model
        return self._client.post(
            "/story/api/parseWork/videoGen/submit", data=data, source=source
        )

    def result(self, task_id: str, source: str = "查询豆包视频生成任务结果-SDK") -> dict:
        """
        查询视频生成任务结果

        :param task_id: 任务 ID（submit 接口返回）
        :return: 视频生成结果字典
        """
        return self._client.post(
            "/story/api/parseWork/videoGen/result",
            data={"taskId": task_id},
            source=source,
        )

    # ─── Seedance 2.0（新端点） ──────────────────────────────

    def seedance_submit(
        self,
        prompt: str,
        aspect_ratio: str = "adaptive",
        duration: int = 5,
        resolution: str = "720p",
        generate_audio: bool = True,
        return_last_frame: bool = False,
        image_with_roles: Optional[List[Dict[str, Any]]] = None,
        url: str = None,
        role: str = None,
        source: str = "豆包 Seedance 2.0 视频生成（新端点）-SDK",
    ) -> dict:
        """
        提交 Seedance 2.0 视频生成任务（新端点）

        支持文生视频、首帧/首尾帧图生视频、多模态参考生视频。

        :param prompt: 生成提示词（必填）
        :param aspect_ratio: 视频宽高比：21:9、16:9、4:3、1:1、3:4、9:16、
                             adaptive（由上游根据输入素材自动选择）
        :param duration: 视频时长（秒），取值范围 4-15
        :param resolution: 视频分辨率：480p、720p，默认 720p
        :param generate_audio: 是否自动生成配音/背景音乐
        :param return_last_frame: 是否返回视频最后一帧图片
        :param image_with_roles: 参考图片列表，每项如
            {"url": "图片URL", "role": "first_frame/last_frame/reference_image"}，
            first_frame/last_frame 最多 1 张，reference_image 最多 9 张
        :param url: 参考图片 URL
        :param role: 图片角色标识：first_frame（首帧图，最多1张）、
            last_frame（尾帧图，最多1张）、reference_image（参考图，最多9张）
        :return: 含 taskId 的字典
        """
        data: Dict[str, Any] = {
            "prompt": prompt,
            "aspectRatio": aspect_ratio,
            "duration": duration,
            "resolution": resolution,
            "generateAudio": generate_audio,
            "returnLastFrame": return_last_frame,
        }
        if image_with_roles:
            data["imageWithRoles"] = image_with_roles
        if url is not None:
            data["url"] = url
        if role is not None:
            data["role"] = role
        return self._client.post(
            "/story/api/parseWork/videoGen/seedanceSubmit", data=data, source=source
        )

    def seedance_result(
        self, task_id: str, source: str = "查询 Seedance 2.0 视频生成结果（新端点）-SDK"
    ) -> dict:
        """
        查询 Seedance 2.0 视频生成结果（新端点）

        :param task_id: 任务 ID（由 seedance_submit 返回）
        :return: 视频生成结果字典，包含 status/progress/videoUrl/failReason 等。
                 status 取值 completed/processing/failed
        """
        return self._client.post(
            "/story/api/parseWork/videoGen/seedanceResult",
            data={"taskId": task_id},
            source=source,
        )

    # ─── Seedance 2.5 ────────────────────────────────────────

    def seedance25_submit(
        self,
        prompt: str,
        video_operation: str = None,
        duration: int = None,
        aspect_ratio: str = None,
        image_urls: Optional[List[str]] = None,
        image_with_roles: Optional[List[Dict[str, Any]]] = None,
        video_with_roles: Optional[List[Dict[str, Any]]] = None,
        audio_with_roles: Optional[List[Dict[str, Any]]] = None,
        resolution: str = None,
        output_format: str = None,
        generate_audio: bool = None,
        return_last_frame: bool = None,
        seed: int = None,
        watermark: bool = None,
        tools: Optional[List[Dict[str, Any]]] = None,
        source: str = "提交 Seedance 2.5 视频生成任务-SDK",
    ) -> dict:
        """
        提交 Seedance 2.5 视频生成任务

        支持文生视频、首帧/首尾帧图生视频、视频编辑、视频延长、多模态参考生视频。
        积分按分辨率×时长动态扣除（480p=25积分/秒、720p=50积分/秒、1080p=100积分/秒、4k=180积分/秒）。

        :param prompt: 视频内容描述（必填），引用素材时使用"图片1""视频1""音频1"等标签
        :param video_operation: 视频业务类型：generate（生成）、edit（编辑）、extend（延长），默认 generate；
            edit 与 extend 至少需要一个 videoWithRoles；edit 只能使用 duration=-1
        :param duration: 输出视频时长（秒），范围 4-30，-1 表示模型自动选择；
            未传或 -1 时按最大 30 秒预扣，完成时按实际时长退还差额
        :param aspect_ratio: 视频宽高比：21:9、16:9、4:3、1:1、3:4、9:16、adaptive；
            edit、extend 以及含 first_frame/last_frame 的首帧/首尾帧任务统一使用 adaptive
        :param image_urls: 兼容模式的图片 URL 数组，均按 reference_image 处理，不会作为首帧或尾帧；
            不能与 image_with_roles 同时传
        :param image_with_roles: 带角色的图片数组（最多 30 张），每项如
            {"url": "图片URL", "role": "first_frame/last_frame/reference_image",
             "realAvatarGroupId": "真人形象认证组ID"}；
            首尾帧模式与参考图模式不能混用
        :param video_with_roles: 参考视频数组（最多 10 段），每项如
            {"url": "视频URL", "role": "reference_video"}
        :param audio_with_roles: 参考音频数组（最多 10 段），每项如
            {"url": "音频URL", "role": "reference_audio"}
        :param resolution: 视频分辨率：480p、720p、1080p、4k（输出帧率 24fps）
        :param output_format: 输出格式：mp4、mov，默认 mp4
        :param generate_audio: 是否生成同步音频，默认 true
        :param return_last_frame: 是否返回生成视频的尾帧图像，默认 false
        :param seed: 随机种子，取值范围 [-1, 2^32-1]
        :param watermark: 是否在生成视频中添加水印，默认 false
        :param tools: 可选工具列表，如 [{"type": "web_search"}]；
            仅适用于纯文生视频，不能与图片/视频/音频输入同时使用
        :return: 含 taskId 的字典
        """
        data: Dict[str, Any] = {"prompt": prompt}
        if video_operation is not None:
            data["videoOperation"] = video_operation
        if duration is not None:
            data["duration"] = duration
        if aspect_ratio is not None:
            data["aspectRatio"] = aspect_ratio
        if image_urls is not None:
            data["imageUrls"] = image_urls
        if image_with_roles is not None:
            data["imageWithRoles"] = image_with_roles
        if video_with_roles is not None:
            data["videoWithRoles"] = video_with_roles
        if audio_with_roles is not None:
            data["audioWithRoles"] = audio_with_roles
        if resolution is not None:
            data["resolution"] = resolution
        if output_format is not None:
            data["outputFormat"] = output_format
        if generate_audio is not None:
            data["generateAudio"] = generate_audio
        if return_last_frame is not None:
            data["returnLastFrame"] = return_last_frame
        if seed is not None:
            data["seed"] = seed
        if watermark is not None:
            data["watermark"] = watermark
        if tools is not None:
            data["tools"] = tools
        return self._client.post(
            "/story/api/parseWork/videoGen/seedance25Submit", data=data, source=source
        )

    def seedance25_result(
        self, task_id: str, source: str = "查询 Seedance 2.5 视频生成结果-SDK"
    ) -> dict:
        """
        查询 Seedance 2.5 视频生成结果

        :param task_id: 任务 ID（由 seedance25_submit 返回）
        :return: 视频生成结果字典，包含 status/progress/videoUrl/lastFrameUrl 等，
                 status 取值 completed/processing/failed；视频 URL 会自动转存到 OSS
        """
        return self._client.post(
            "/story/api/parseWork/videoGen/seedance25Result",
            data={"taskId": task_id},
            source=source,
        )
