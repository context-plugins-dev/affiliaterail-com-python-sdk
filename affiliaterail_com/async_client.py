from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_keys import AsyncApiKeys
from .apis.applications import AsyncApplications
from .apis.balances import AsyncBalances
from .apis.clicks import AsyncClicks
from .apis.commission_rules import AsyncCommissionRules
from .apis.commissions import AsyncCommissions
from .apis.coupons import AsyncCoupons
from .apis.customers import AsyncCustomers
from .apis.groups import AsyncGroups
from .apis.links import AsyncLinks
from .apis.messaging import AsyncMessaging
from .apis.partners import AsyncPartners
from .apis.payout_batches import AsyncPayoutBatches
from .apis.payouts import AsyncPayouts
from .apis.programs import AsyncPrograms
from .apis.recruit_affiliates_ai import AsyncRecruitAffiliatesAi
from .apis.recruit_affiliates_webhooks import AsyncRecruitAffiliatesWebhooks
from .apis.referrals import AsyncReferrals
from .apis.reports import AsyncReports
from .apis.resources import AsyncResources
from .apis.risk import AsyncRisk
from .apis.sales import AsyncSales
from .apis.tags import AsyncTags
from .apis.tax_forms import AsyncTaxForms
from .apis.webhook_endpoints import AsyncWebhookEndpoints
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAffiliaterailComClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAffiliaterailComClient(BaseAffiliaterailComClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AffiliaterailComClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("AFFILIATERAIL_COM_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def api_keys(self) -> AsyncApiKeys:
        return AsyncApiKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def balances(self) -> AsyncBalances:
        return AsyncBalances(self._raw_client, self._server, self._auth)

    @cached_property
    def clicks(self) -> AsyncClicks:
        return AsyncClicks(self._raw_client, self._server, self._auth)

    @cached_property
    def commission_rules(self) -> AsyncCommissionRules:
        return AsyncCommissionRules(self._raw_client, self._server, self._auth)

    @cached_property
    def commissions(self) -> AsyncCommissions:
        return AsyncCommissions(self._raw_client, self._server, self._auth)

    @cached_property
    def coupons(self) -> AsyncCoupons:
        return AsyncCoupons(self._raw_client, self._server, self._auth)

    @cached_property
    def customers(self) -> AsyncCustomers:
        return AsyncCustomers(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> AsyncGroups:
        return AsyncGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> AsyncLinks:
        return AsyncLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def messaging(self) -> AsyncMessaging:
        return AsyncMessaging(self._raw_client, self._server, self._auth)

    @cached_property
    def partners(self) -> AsyncPartners:
        return AsyncPartners(self._raw_client, self._server, self._auth)

    @cached_property
    def payout_batches(self) -> AsyncPayoutBatches:
        return AsyncPayoutBatches(self._raw_client, self._server, self._auth)

    @cached_property
    def payouts(self) -> AsyncPayouts:
        return AsyncPayouts(self._raw_client, self._server, self._auth)

    @cached_property
    def programs(self) -> AsyncPrograms:
        return AsyncPrograms(self._raw_client, self._server, self._auth)

    @cached_property
    def recruit_affiliates_webhooks(self) -> AsyncRecruitAffiliatesWebhooks:
        return AsyncRecruitAffiliatesWebhooks(self._raw_client, self._server, self._auth)

    @cached_property
    def recruit_affiliates_ai(self) -> AsyncRecruitAffiliatesAi:
        return AsyncRecruitAffiliatesAi(self._raw_client, self._server, self._auth)

    @cached_property
    def referrals(self) -> AsyncReferrals:
        return AsyncReferrals(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> AsyncReports:
        return AsyncReports(self._raw_client, self._server, self._auth)

    @cached_property
    def resources(self) -> AsyncResources:
        return AsyncResources(self._raw_client, self._server, self._auth)

    @cached_property
    def risk(self) -> AsyncRisk:
        return AsyncRisk(self._raw_client, self._server, self._auth)

    @cached_property
    def sales(self) -> AsyncSales:
        return AsyncSales(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def tax_forms(self) -> AsyncTaxForms:
        return AsyncTaxForms(self._raw_client, self._server, self._auth)

    @cached_property
    def webhook_endpoints(self) -> AsyncWebhookEndpoints:
        return AsyncWebhookEndpoints(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAffiliaterailComClient
