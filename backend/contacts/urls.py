from django.urls import path
from contacts.views import (
    ContactsListView,
    ContactDetailView,
    ContactDeleteView,
    ContactsAddView,
    ContactsEditView
)

urlpatterns = [
    path('', ContactsListView.as_view(), name='contacts_list'),
    path('add/', ContactsAddView.as_view(), name='contacts_add'),
    path('<int:pk>/', ContactDetailView.as_view(), name='contacts_detail'),
    path('<int:pk>/edit/', ContactsEditView.as_view(), name='contacts_edit'),
    path('<int:pk>/delete/', ContactDeleteView.as_view(), name='contacts_delete'),
]