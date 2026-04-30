# 2026 Mekarge OSS and Maintainers
# Licensed under the MIT License. See LICENSE file in the project root
# for full license information.


class A3Issuer:
    def __init__(self, issuer_path: str):
        self.__issuer_url = (
            f"https://a3.mekarge.com/auth/{issuer_path.rstrip('/')}"
        )
        self.__configuration_url = (
            f"{self.__issuer_url}/.well-known/openid-configuration"
        )

    def issuer_url(self) -> str:
        return self.__issuer_url

    def configuration_url(self) -> str:
        return self.__configuration_url
