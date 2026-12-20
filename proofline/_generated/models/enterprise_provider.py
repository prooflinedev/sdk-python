from enum import StrEnum


class EnterpriseProvider(StrEnum):
    OIDC_CUSTOM = "oidc_custom"
    OIDC_GITHUB_ENTERPRISE = "oidc_github_enterprise"
    OIDC_GITLAB = "oidc_gitlab"
    SAML_CUSTOM = "saml_custom"
    SAML_GOOGLE = "saml_google"
    SAML_MICROSOFT = "saml_microsoft"
    SAML_OKTA = "saml_okta"

    def __str__(self) -> str:
        return str(self.value)
