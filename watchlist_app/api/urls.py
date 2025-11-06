from django.urls import path, include
from rest_framework.routers import DefaultRouter
# from watchlist_app.api.views import movie_list, movie_details
# StreamPlatformAV, StreamPlatformDetailAV
from watchlist_app.api.views import WatchListListAV, WatchListDetailAV, ReviewList, ReviewDetail, ReviewCreate, StreamPlatformVS, UserReview, WatchlistTest

router = DefaultRouter()
router.register('streams', StreamPlatformVS, basename='streams')


urlpatterns = [
    path('list/', WatchListListAV.as_view(), name='movie-list'),
    path('<int:pk>/', WatchListDetailAV.as_view(), name='movie-details'),
    # path('stream/', StreamPlatformAV.as_view(), name='platform-list'),
    # path('stream/<int:pk>/', StreamPlatformDetailAV.as_view(),name='platform-detail' ),

    # path('review/', ReviewList.as_view(), name='movie-review'),
    # path('review/<int:pk>/', ReviewDetail.as_view(), name='movie-detail')

    path('', include(router.urls)),
    path('<int:pk>/review-create/', ReviewCreate.as_view(), name='review-create'),
    path('<int:pk>/reviews/', ReviewList.as_view(), name='movie-review'),
    path('review/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),

    
    #using parameters to filter
    path('review/', UserReview.as_view(), name='user-review'),
    #using query to filter
    #path('review/<str:username>/', UserReview.as_view(), name='user-review')
    
    path('list-search/', WatchlistTest.as_view(), name='watch-list')

]


# Function based
# urlpatterns = [
#     path('list/', movie_list, name='movie-list'),
#     path('<int:pk>', movie_details, name='movie-details')
# ]
