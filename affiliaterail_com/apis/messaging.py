from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_v1_campaigns_by_id_error import GetV1CampaignsByIdErrorBody, get_v1_campaigns_by_id_error_mapper
from ..errors.get_v1_campaigns_error import GetV1CampaignsErrorBody, get_v1_campaigns_error_mapper
from ..errors.get_v1_sequences_error import GetV1SequencesErrorBody, get_v1_sequences_error_mapper
from ..errors.post_v1_campaigns_by_id_send_error import (
    PostV1CampaignsByIdSendErrorBody,
    post_v1_campaigns_by_id_send_error_mapper,
)
from ..errors.post_v1_sequences_by_id_pause_error import (
    PostV1SequencesByIdPauseErrorBody,
    post_v1_sequences_by_id_pause_error_mapper,
)
from ..errors.post_v1_sequences_by_id_resume_error import (
    PostV1SequencesByIdResumeErrorBody,
    post_v1_sequences_by_id_resume_error_mapper,
)
from ..models.campaign import Campaign
from ..models.campaign_list import CampaignList
from ..models.campaign_send import CampaignSend, CampaignSendDict
from ..models.sequence_action import SequenceAction, SequenceActionDict
from ..models.sequence_list import SequenceList
from ..models.sequence_model import SequenceModel
from ..models.sequence_resume import SequenceResume, SequenceResumeDict
from ..server.server import Server


class Messaging:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MessagingWithRawResponse(client, server, auth)

    def get_v1_campaigns(self, program_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CampaignList:
        """Newest first, with delivery stats. Drafts are composed in the dashboard.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaigns

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_campaigns(program_id, request_options=request_options))

    def get_v1_campaigns_by_id(
        self, id_: str, program_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Campaign:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_campaigns_by_id(id_, program_id, request_options=request_options))

    def get_v1_sequences(self, program_id: str, *, request_options: RequestOptionsOrDict | None = None) -> SequenceList:
        """Every sequence with its trigger, step count and enrolment counts.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sequences

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_sequences(program_id, request_options=request_options))

    def post_v1_campaigns_by_id_send(
        self, id_: str, body: CampaignSend | CampaignSendDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Campaign:
        """Sends a draft or paused campaign now, to the audience saved on it: the audience is queued atomically and the
        sender runs exactly as the dashboard's Send button. Refused when nobody matches the audience or the campaign is
        not sendable from its current state.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign, now sending

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_campaigns_by_id_send(id_, body, request_options=request_options))

    def post_v1_sequences_by_id_pause(
        self,
        id_: str,
        body: SequenceAction | SequenceActionDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SequenceModel:
        """Nobody is dropped: a paused sequence advances nobody, and resuming carries each partner on from the step they
        were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The paused sequence

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_sequences_by_id_pause(id_, body, request_options=request_options))

    def post_v1_sequences_by_id_resume(
        self,
        id_: str,
        body: SequenceResume | SequenceResumeDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SequenceModel:
        """Turns a paused sequence back on. Each enrolled partner carries on from the step they were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The active sequence

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_sequences_by_id_resume(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MessagingWithRawResponse:
        return self._with_raw_response


class AsyncMessaging:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMessagingWithRawResponse(client, server, auth)

    async def get_v1_campaigns(
        self, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignList:
        """Newest first, with delivery stats. Drafts are composed in the dashboard.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaigns

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_campaigns(program_id, request_options=request_options))

    async def get_v1_campaigns_by_id(
        self, id_: str, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Campaign:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_campaigns_by_id(id_, program_id, request_options=request_options)
        )

    async def get_v1_sequences(
        self, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SequenceList:
        """Every sequence with its trigger, step count and enrolment counts.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sequences

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_sequences(program_id, request_options=request_options))

    async def post_v1_campaigns_by_id_send(
        self,
        id_: str,
        body: CampaignSend | CampaignSendDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Campaign:
        """Sends a draft or paused campaign now, to the audience saved on it: the audience is queued atomically and the
        sender runs exactly as the dashboard's Send button. Refused when nobody matches the audience or the campaign is
        not sendable from its current state.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign, now sending

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_campaigns_by_id_send(id_, body, request_options=request_options)
        )

    async def post_v1_sequences_by_id_pause(
        self,
        id_: str,
        body: SequenceAction | SequenceActionDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SequenceModel:
        """Nobody is dropped: a paused sequence advances nobody, and resuming carries each partner on from the step they
        were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The paused sequence

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_sequences_by_id_pause(id_, body, request_options=request_options)
        )

    async def post_v1_sequences_by_id_resume(
        self,
        id_: str,
        body: SequenceResume | SequenceResumeDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SequenceModel:
        """Turns a paused sequence back on. Each enrolled partner carries on from the step they were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The active sequence

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_sequences_by_id_resume(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMessagingWithRawResponse:
        return self._with_raw_response


class MessagingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_campaigns(
        self, program_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignList, GetV1CampaignsErrorBody]:
        """Newest first, with delivery stats. Drafts are composed in the dashboard.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/campaigns"),
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CampaignList],
            error_mapper=get_v1_campaigns_error_mapper,
            request_options=request_options,
        )

    def get_v1_campaigns_by_id(
        self, id_: str, program_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Campaign, GetV1CampaignsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=get_v1_campaigns_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_sequences(
        self, program_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SequenceList, GetV1SequencesErrorBody]:
        """Every sequence with its trigger, step count and enrolment counts.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sequences"),
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SequenceList],
            error_mapper=get_v1_sequences_error_mapper,
            request_options=request_options,
        )

    def post_v1_campaigns_by_id_send(
        self, id_: str, body: CampaignSend | CampaignSendDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Campaign, PostV1CampaignsByIdSendErrorBody]:
        """Sends a draft or paused campaign now, to the audience saved on it: the audience is queued atomically and the
        sender runs exactly as the dashboard's Send button. Refused when nobody matches the audience or the campaign is
        not sendable from its current state.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/campaigns/{id}/send"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignSend | CampaignSendDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Campaign],
            error_mapper=post_v1_campaigns_by_id_send_error_mapper,
            request_options=request_options,
        )

    def post_v1_sequences_by_id_pause(
        self,
        id_: str,
        body: SequenceAction | SequenceActionDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SequenceModel, PostV1SequencesByIdPauseErrorBody]:
        """Nobody is dropped: a paused sequence advances nobody, and resuming carries each partner on from the step they
        were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sequences/{id}/pause"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequenceAction | SequenceActionDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SequenceModel],
            error_mapper=post_v1_sequences_by_id_pause_error_mapper,
            request_options=request_options,
        )

    def post_v1_sequences_by_id_resume(
        self,
        id_: str,
        body: SequenceResume | SequenceResumeDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SequenceModel, PostV1SequencesByIdResumeErrorBody]:
        """Turns a paused sequence back on. Each enrolled partner carries on from the step they were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sequences/{id}/resume"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequenceResume | SequenceResumeDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SequenceModel],
            error_mapper=post_v1_sequences_by_id_resume_error_mapper,
            request_options=request_options,
        )


class AsyncMessagingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_campaigns(
        self, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignList, GetV1CampaignsErrorBody]:
        """Newest first, with delivery stats. Drafts are composed in the dashboard.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/campaigns"),
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CampaignList],
            error_mapper=get_v1_campaigns_error_mapper,
            request_options=request_options,
        )

    async def get_v1_campaigns_by_id(
        self, id_: str, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Campaign, GetV1CampaignsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=get_v1_campaigns_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_sequences(
        self, program_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SequenceList, GetV1SequencesErrorBody]:
        """Every sequence with its trigger, step count and enrolment counts.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sequences"),
            query_params=[param[str]("program_id", program_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SequenceList],
            error_mapper=get_v1_sequences_error_mapper,
            request_options=request_options,
        )

    async def post_v1_campaigns_by_id_send(
        self,
        id_: str,
        body: CampaignSend | CampaignSendDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Campaign, PostV1CampaignsByIdSendErrorBody]:
        """Sends a draft or paused campaign now, to the audience saved on it: the audience is queued atomically and the
        sender runs exactly as the dashboard's Send button. Refused when nobody matches the audience or the campaign is
        not sendable from its current state.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/campaigns/{id}/send"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignSend | CampaignSendDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Campaign],
            error_mapper=post_v1_campaigns_by_id_send_error_mapper,
            request_options=request_options,
        )

    async def post_v1_sequences_by_id_pause(
        self,
        id_: str,
        body: SequenceAction | SequenceActionDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SequenceModel, PostV1SequencesByIdPauseErrorBody]:
        """Nobody is dropped: a paused sequence advances nobody, and resuming carries each partner on from the step they
        were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sequences/{id}/pause"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequenceAction | SequenceActionDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SequenceModel],
            error_mapper=post_v1_sequences_by_id_pause_error_mapper,
            request_options=request_options,
        )

    async def post_v1_sequences_by_id_resume(
        self,
        id_: str,
        body: SequenceResume | SequenceResumeDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SequenceModel, PostV1SequencesByIdResumeErrorBody]:
        """Turns a paused sequence back on. Each enrolled partner carries on from the step they were on.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sequences/{id}/resume"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequenceResume | SequenceResumeDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SequenceModel],
            error_mapper=post_v1_sequences_by_id_resume_error_mapper,
            request_options=request_options,
        )
