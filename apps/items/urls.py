from django.urls import path
from apps.items import api_views
from apps.items import views


app_name = "items"


urlpatterns = [

    path(
        "",
        views.found_items,
        name="found_items"
    ),

    path(
        "<int:pk>/delete/",
        views.item_delete,
        name="delete"
    ),

    # API endpoints
    path(
        "api/<int:pk>/",
        api_views.api_item_detail,
        name="api_item_detail"
    ),
    path(
        "api/create/",
        api_views.api_item_create,
        name="api_item_create"
    ),

    path(
        "api/<int:pk>/cancel/",
        api_views.api_item_cancel,
        name="api_item_cancel",
    ),

]