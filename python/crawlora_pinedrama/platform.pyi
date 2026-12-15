from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPinedramaScenesResponseDoc = TypedDict('ModelPinedramaScenesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelPinedramaScene]],
    'msg': NotRequired[str],
}, total=False)

ModelPinedramaScene = TypedDict('ModelPinedramaScene', {
    'name': NotRequired[str],
    'served': NotRequired[bool],
    'value': NotRequired[int],
}, total=False)

ModelPinedramaBrowseResponseDoc = TypedDict('ModelPinedramaBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinedramaBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinedramaBrowseResponse = TypedDict('ModelPinedramaBrowseResponse', {
    'collections': NotRequired[list[ModelPinedramaCollection]],
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
}, total=False)

ModelPinedramaCollection = TypedDict('ModelPinedramaCollection', {
    'categories': NotRequired[str],
    'cover': NotRequired[ModelPinedramaCover],
    'episode_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'label_hot': NotRequired[bool],
    'label_new': NotRequired[bool],
    'limited_free': NotRequired[bool],
    'locale': NotRequired[str],
    'tags': NotRequired[list[ModelPinedramaTag]],
    'title': NotRequired[str],
    'views': NotRequired[int],
}, total=False)

ModelPinedramaTag = TypedDict('ModelPinedramaTag', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelPinedramaCover = TypedDict('ModelPinedramaCover', {
    'height': NotRequired[int],
    'uri': NotRequired[str],
    'url_list': NotRequired[list[str]],
    'width': NotRequired[int],
}, total=False)

ModelPinedramaHomeResponseDoc = TypedDict('ModelPinedramaHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinedramaHomeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinedramaHomeResponse = TypedDict('ModelPinedramaHomeResponse', {
    'banner': NotRequired[ModelPinedramaBanner],
    'collections': NotRequired[list[ModelPinedramaCollection]],
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'pagination_note': NotRequired[str],
    'scene': NotRequired[int],
    'scene_name': NotRequired[str],
}, total=False)

ModelPinedramaBanner = TypedDict('ModelPinedramaBanner', {
    'image_url': NotRequired[str],
    'subtitle': NotRequired[str],
    'subtitle_inner_color': NotRequired[str],
    'subtitle_outer_color': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPinedramaFiltersResponseDoc = TypedDict('ModelPinedramaFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinedramaTaxonomyResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinedramaTaxonomyResponse = TypedDict('ModelPinedramaTaxonomyResponse', {
    'extras': NotRequired[dict[str, Any]],
    'filtering_note': NotRequired[str],
    'groups': NotRequired[list[ModelPinedramaFilterGroup]],
    'total_values': NotRequired[int],
}, total=False)

ModelPinedramaFilterGroup = TypedDict('ModelPinedramaFilterGroup', {
    'all': NotRequired[ModelPinedramaFilter],
    'key': NotRequired[str],
    'values': NotRequired[list[ModelPinedramaFilter]],
}, total=False)

ModelPinedramaFilter = TypedDict('ModelPinedramaFilter', {
    'filter_type': NotRequired[int],
    'filters': NotRequired[bool],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'name_en': NotRequired[str],
    'recent_days': NotRequired[int],
}, total=False)

ModelPinedramaDramaResponseDoc = TypedDict('ModelPinedramaDramaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinedramaDramaResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinedramaDramaResponse = TypedDict('ModelPinedramaDramaResponse', {
    'collection_id': NotRequired[str],
    'creator_uid': NotRequired[str],
    'episode_count': NotRequired[int],
    'episodes': NotRequired[list[ModelPinedramaEpisode]],
    'extras': NotRequired[dict[str, Any]],
    'short_cut_num': NotRequired[int],
}, total=False)

ModelPinedramaEpisode = TypedDict('ModelPinedramaEpisode', {
    'extras': NotRequired[dict[str, Any]],
    'has_purchased': NotRequired[bool],
    'is_intro': NotRequired[bool],
    'is_paid': NotRequired[bool],
    'limited_free': NotRequired[bool],
    'num': NotRequired[int],
    'seq_id': NotRequired[int],
    'video_id': NotRequired[str],
}, total=False)

PinedramaBrowseResponse = ModelPinedramaBrowseResponseDoc
PinedramaBrowseParams = TypedDict('PinedramaBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaDramaResponse = ModelPinedramaDramaResponseDoc
PinedramaDramaParams = TypedDict('PinedramaDramaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection_id': Required[str],
}, total=False)

PinedramaFiltersResponse = ModelPinedramaFiltersResponseDoc
PinedramaFiltersParams = TypedDict('PinedramaFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PinedramaHomeResponse = ModelPinedramaHomeResponseDoc
PinedramaHomeParams = TypedDict('PinedramaHomeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'scene': NotRequired[Literal[1, 5]],
    'cursor': NotRequired[str],
}, total=False)

PinedramaRecentResponse = ModelPinedramaBrowseResponseDoc
PinedramaRecentParams = TypedDict('PinedramaRecentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'days': NotRequired[Literal[7, 30]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaScenesResponse = ModelPinedramaScenesResponseDoc
PinedramaScenesParams = TypedDict('PinedramaScenesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class PinedramaGroup:
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseDefaultParams]) -> PinedramaBrowseResponse: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaStreamParams]) -> BinaryIO: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaTextResponseParams]) -> str: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaDefaultParams]) -> PinedramaDramaResponse: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersDefaultParams]) -> PinedramaFiltersResponse: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeDefaultParams]) -> PinedramaHomeResponse: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentStreamParams]) -> BinaryIO: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentTextResponseParams]) -> str: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentDefaultParams]) -> PinedramaRecentResponse: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesStreamParams]) -> BinaryIO: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesTextResponseParams]) -> str: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesDefaultParams]) -> PinedramaScenesResponse: ...

OperationId = Literal[
    'pinedrama-browse',
    'pinedrama-drama',
    'pinedrama-filters',
    'pinedrama-home',
    'pinedrama-recent',
    'pinedrama-scenes',
]

class CrawloraClient:
    pinedrama: PinedramaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-browse'],
        params: PinedramaBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-drama'],
        params: PinedramaDramaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaDramaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-filters'],
        params: PinedramaFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-home'],
        params: PinedramaHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaHomeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-recent'],
        params: PinedramaRecentParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaRecentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinedrama-scenes'],
        params: PinedramaScenesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaScenesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-browse'],
        params: PinedramaBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-drama'],
        params: PinedramaDramaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaDramaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-filters'],
        params: PinedramaFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-home'],
        params: PinedramaHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaHomeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-recent'],
        params: PinedramaRecentParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaRecentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinedrama-scenes'],
        params: PinedramaScenesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinedramaScenesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PineDramaClient(CrawloraClient):
    def __enter__(self) -> PineDramaClient: ...
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[PinedramaBrowseDefaultParams]) -> PinedramaBrowseResponse: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaStreamParams]) -> BinaryIO: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaTextResponseParams]) -> str: ...
    @overload
    def drama(self, **params: Unpack[PinedramaDramaDefaultParams]) -> PinedramaDramaResponse: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[PinedramaFiltersDefaultParams]) -> PinedramaFiltersResponse: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[PinedramaHomeDefaultParams]) -> PinedramaHomeResponse: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentStreamParams]) -> BinaryIO: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentTextResponseParams]) -> str: ...
    @overload
    def recent(self, **params: Unpack[PinedramaRecentDefaultParams]) -> PinedramaRecentResponse: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesStreamParams]) -> BinaryIO: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesTextResponseParams]) -> str: ...
    @overload
    def scenes(self, **params: Unpack[PinedramaScenesDefaultParams]) -> PinedramaScenesResponse: ...

class AsyncPineDramaClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPineDramaClient: ...
    pinedrama: _AsyncPinedramaGroup
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseDefaultParams]) -> PinedramaBrowseResponse: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaStreamParams]) -> BinaryIO: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaTextResponseParams]) -> str: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaDefaultParams]) -> PinedramaDramaResponse: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersDefaultParams]) -> PinedramaFiltersResponse: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeDefaultParams]) -> PinedramaHomeResponse: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentStreamParams]) -> BinaryIO: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentTextResponseParams]) -> str: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentDefaultParams]) -> PinedramaRecentResponse: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesStreamParams]) -> BinaryIO: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesTextResponseParams]) -> str: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesDefaultParams]) -> PinedramaScenesResponse: ...

class _AsyncPinedramaGroup:
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[PinedramaBrowseDefaultParams]) -> PinedramaBrowseResponse: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaStreamParams]) -> BinaryIO: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaTextResponseParams]) -> str: ...
    @overload
    async def drama(self, **params: Unpack[PinedramaDramaDefaultParams]) -> PinedramaDramaResponse: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[PinedramaFiltersDefaultParams]) -> PinedramaFiltersResponse: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[PinedramaHomeDefaultParams]) -> PinedramaHomeResponse: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentStreamParams]) -> BinaryIO: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentTextResponseParams]) -> str: ...
    @overload
    async def recent(self, **params: Unpack[PinedramaRecentDefaultParams]) -> PinedramaRecentResponse: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesStreamParams]) -> BinaryIO: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesTextResponseParams]) -> str: ...
    @overload
    async def scenes(self, **params: Unpack[PinedramaScenesDefaultParams]) -> PinedramaScenesResponse: ...

PinedramaBrowseDefaultParams = TypedDict('PinedramaBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaBrowseTextResponseParams = TypedDict('PinedramaBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaBrowseStreamParams = TypedDict('PinedramaBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaDramaDefaultParams = TypedDict('PinedramaDramaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection_id': Required[str],
}, total=False)

PinedramaDramaTextResponseParams = TypedDict('PinedramaDramaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection_id': Required[str],
}, total=False)

PinedramaDramaStreamParams = TypedDict('PinedramaDramaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection_id': Required[str],
}, total=False)

PinedramaFiltersDefaultParams = TypedDict('PinedramaFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PinedramaFiltersTextResponseParams = TypedDict('PinedramaFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PinedramaFiltersStreamParams = TypedDict('PinedramaFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PinedramaHomeDefaultParams = TypedDict('PinedramaHomeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'scene': NotRequired[Literal[1, 5]],
    'cursor': NotRequired[str],
}, total=False)

PinedramaHomeTextResponseParams = TypedDict('PinedramaHomeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'scene': NotRequired[Literal[1, 5]],
    'cursor': NotRequired[str],
}, total=False)

PinedramaHomeStreamParams = TypedDict('PinedramaHomeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'scene': NotRequired[Literal[1, 5]],
    'cursor': NotRequired[str],
}, total=False)

PinedramaRecentDefaultParams = TypedDict('PinedramaRecentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'days': NotRequired[Literal[7, 30]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaRecentTextResponseParams = TypedDict('PinedramaRecentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'days': NotRequired[Literal[7, 30]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaRecentStreamParams = TypedDict('PinedramaRecentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'days': NotRequired[Literal[7, 30]],
    'cursor': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

PinedramaScenesDefaultParams = TypedDict('PinedramaScenesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PinedramaScenesTextResponseParams = TypedDict('PinedramaScenesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PinedramaScenesStreamParams = TypedDict('PinedramaScenesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
