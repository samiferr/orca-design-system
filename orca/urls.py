from django.urls import path

from . import views

app_name = "orca"

urlpatterns = [
    path("", views.home, name="home"),
    path("primitives/", views.primitives, name="index"),
    path("simple-components/", views.simple_components, name="simple"),
    path("complex-components/", views.complex_components, name="complex"),
    path("page-templates/", views.templates, name="templates"),
    path("components/", views.moved, {"to": "orca:simple"}, name="old-components"),
    path("patterns/", views.moved, {"to": "orca:complex"}, name="old-patterns"),
    path("templates/", views.moved, {"to": "orca:templates"}, name="old-templates"),
    path("preview/<slug:element_id>/", views.template_preview, name="preview"),
    path("guide/<slug:slug>/", views.guide, name="guide"),
    path("tokens/", views.token_list, name="tokens"),
    path("icons/", views.icon_list, name="icons"),
    path("javascript/", views.javascript, name="javascript"),
    path("catalogue.json", views.catalogue_json, name="catalogue-json"),
    path("<slug:element_id>/", views.element, name="element"),
]
