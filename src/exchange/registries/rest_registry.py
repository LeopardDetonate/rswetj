# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from src.core.interfaces.exchange_rest_service import ExchangeRestService
from src.core.registry import Registry


class RestRegistry(Registry[str, ExchangeRestService]):
    def register_service(self, provider: ExchangeRestService):
        self.register(provider.get_provider_name(), provider)

    def get_service(self, provider_name: str) -> ExchangeRestService:
        return self.get(provider_name)

    def get_registered_services(self):
        return self.keys()
