from django.contrib.admin.apps import AdminConfig


class LocalAdminConfig(AdminConfig):
    default_site = "ppa.admin.LocalAdminSite"
