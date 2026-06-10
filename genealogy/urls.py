from django.urls import path

from .views import (
    FullTreeDataAPIView,
    FullTreePageView,
    MarriageCreateAPIView,
    ParentChildCreateAPIView,
    PersonCreateAPIView,
    PersonDetailAPIView,
    PersonSearchAPIView,
    PersonUpdateAPIView,
    PhotoUploadAPIView,
)

app_name = "genealogy"

urlpatterns = [
    path("tree/", FullTreePageView.as_view(), name="tree"),
    path("api/tree/", FullTreeDataAPIView.as_view(), name="tree-data"),
    path("api/people/", PersonSearchAPIView.as_view(), name="people-search"),
    path("api/people/create/", PersonCreateAPIView.as_view(), name="person-create"),
    path("api/people/<uuid:person_id>/", PersonDetailAPIView.as_view(), name="person-detail"),
    path("api/people/<uuid:person_id>/update/", PersonUpdateAPIView.as_view(), name="person-update"),
    path("api/marriages/create/", MarriageCreateAPIView.as_view(), name="marriage-create"),
    path("api/parent-child/create/", ParentChildCreateAPIView.as_view(), name="parent-child-create"),
    path("api/photos/create/", PhotoUploadAPIView.as_view(), name="photo-create"),
]
