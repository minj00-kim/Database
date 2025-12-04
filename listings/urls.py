from django.urls import path

from . import listings_views, favorite_views, chat_views, report_views
# 👇 geo_views, views 이런 건 이제 안 씀
# from . import geo_views

app_name = "listings"

urlpatterns = [
    # 메인 목록
    path("", listings_views.listing_list, name="listing_list"),

    # CRUD
    path("new/", listings_views.listing_create, name="listing_create"),
    path("<int:pk>/", listings_views.listing_detail, name="listing_detail"),
    path("<int:pk>/edit/", listings_views.listing_update, name="listing_update"),
    path("<int:pk>/delete/", listings_views.listing_delete, name="listing_delete"),

    # 찜
    path("<int:pk>/favorite/", favorite_views.toggle_favorite, name="toggle_favorite"),
    path("favorites/", favorite_views.favorite_list, name="favorite_list"),

    # 내 상점
    path("my-store/<int:pk>/", listings_views.my_store, name="my_store"),

    # 신고
    path("report/user/<int:user_pk>/", report_views.report_user, name="report_user"),
    path("report/listing/<int:listing_pk>/", report_views.report_listing, name="report_listing"),
    path("reports/listings/", report_views.reported_listings, name="reported_listings"),

    # 채팅
    path("chats/", chat_views.chat_list, name="chat_list"),
    path("chat/<int:room_id>/", chat_views.chat_room, name="chat_room"),
    path("chat/start/<int:listing_pk>/", chat_views.start_chat, name="start_chat"),
]
