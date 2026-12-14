from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_keys import ApiKeys
from .apis.applications import Applications
from .apis.balances import Balances
from .apis.clicks import Clicks
from .apis.commission_rules import CommissionRules
from .apis.commissions import Commissions
from .apis.coupons import Coupons
from .apis.customers import Customers
from .apis.groups import Groups
from .apis.links import Links
from .apis.messaging import Messaging
from .apis.partners import Partners
from .apis.payout_batches import PayoutBatches
from .apis.payouts import Payouts
from .apis.programs import Programs
from .apis.recruit_affiliates_ai import RecruitAffiliatesAi
from .apis.recruit_affiliates_webhooks import RecruitAffiliatesWebhooks
from .apis.referrals import Referrals
from .apis.reports import Reports
from .apis.resources import Resources
from .apis.risk import Risk
from .apis.sales import Sales
from .apis.tags import Tags
from .apis.tax_forms import TaxForms
from .apis.webhook_endpoints import WebhookEndpoints
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAffiliaterailComClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AffiliaterailComClient(BaseAffiliaterailComClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def api_keys(self) -> ApiKeys:
        return ApiKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> Applications:
        return Applications(self._raw_client, self._server, self._auth)

    @cached_property
    def balances(self) -> Balances:
        return Balances(self._raw_client, self._server, self._auth)

    @cached_property
    def clicks(self) -> Clicks:
        return Clicks(self._raw_client, self._server, self._auth)

    @cached_property
    def commission_rules(self) -> CommissionRules:
        return CommissionRules(self._raw_client, self._server, self._auth)

    @cached_property
    def commissions(self) -> Commissions:
        return Commissions(self._raw_client, self._server, self._auth)

    @cached_property
    def coupons(self) -> Coupons:
        return Coupons(self._raw_client, self._server, self._auth)

    @cached_property
    def customers(self) -> Customers:
        return Customers(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> Groups:
        return Groups(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> Links:
        return Links(self._raw_client, self._server, self._auth)

    @cached_property
    def messaging(self) -> Messaging:
        return Messaging(self._raw_client, self._server, self._auth)

    @cached_property
    def partners(self) -> Partners:
        return Partners(self._raw_client, self._server, self._auth)

    @cached_property
    def payout_batches(self) -> PayoutBatches:
        return PayoutBatches(self._raw_client, self._server, self._auth)

    @cached_property
    def payouts(self) -> Payouts:
        return Payouts(self._raw_client, self._server, self._auth)

    @cached_property
    def programs(self) -> Programs:
        return Programs(self._raw_client, self._server, self._auth)

    @cached_property
    def recruit_affiliates_webhooks(self) -> RecruitAffiliatesWebhooks:
        return RecruitAffiliatesWebhooks(self._raw_client, self._server, self._auth)

    @cached_property
    def recruit_affiliates_ai(self) -> RecruitAffiliatesAi:
        return RecruitAffiliatesAi(self._raw_client, self._server, self._auth)

    @cached_property
    def referrals(self) -> Referrals:
        return Referrals(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> Reports:
        return Reports(self._raw_client, self._server, self._auth)

    @cached_property
    def resources(self) -> Resources:
        return Resources(self._raw_client, self._server, self._auth)

    @cached_property
    def risk(self) -> Risk:
        return Risk(self._raw_client, self._server, self._auth)

    @cached_property
    def sales(self) -> Sales:
        return Sales(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def tax_forms(self) -> TaxForms:
        return TaxForms(self._raw_client, self._server, self._auth)

    @cached_property
    def webhook_endpoints(self) -> WebhookEndpoints:
        return WebhookEndpoints(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AffiliaterailComClient
