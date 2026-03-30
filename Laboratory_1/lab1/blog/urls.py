from django.urls import path, include
from .views import ArticleUpdateView, ArticleDeleteView, ArticleListView, SignUpView

urlpatterns = [
    path('', ArticleListView.as_view(), name='article_list'),
    path('article/<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_edit'),
    path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),

    path('accounts/', include('django.contrib.auth.urls')), 
    
    path('accounts/signup/', SignUpView.as_view(), name='signup'),
]