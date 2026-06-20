from django.urls import path
from . import views

urlpatterns = [
    path('slider/', views.SliderListAPIView.as_view(), name='slider-list'),
    path('operations/', views.OperationListAPIView.as_view(), name='operation-list'),
    path('narrative-categories/', views.NarrativeCategoryListAPIView.as_view(), name='narrative-category-list'),
    path('history-chapters/', views.HistoryChapterListAPIView.as_view(), name='history-chapters'),
    path('leader-narratives/', views.LeaderNarrativeListAPIView.as_view(), name='leader-narratives'),
    path('heartfelt-writings/', views.HeartfeltWritingListCreateAPIView.as_view(), name='heartfelt-writings'),
]