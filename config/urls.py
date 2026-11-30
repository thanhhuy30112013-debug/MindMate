from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [

    # ==========================================================
    # GENERAL PAGES
    # ==========================================================

    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("library/", views.library, name="library"),

    # Chi tiết từng sách
    path(
        "library/book/<str:book_id>/",
        views.book_detail,
        name="book_detail"
    ),

    # Thư viện nghiên cứu
    path(
        "research/",
        views.research,
        name="research"
    ),

    # Chi tiết tài liệu nghiên cứu
    path(
        "research/book/",
        views.research_book_detail,
        name="research_book_detail"
    ),


    # ==========================================================
    # MINDGUIDE
    # ==========================================================

    path(
        "guide/",
        views.guide,
        name="guide"
    ),


    # ==========================================================
    # MINDGUIDE - 10 CHỦ ĐỀ
    # ==========================================================

    path(
        "guide/social-behavior/",
        views.guide_social,
        name="guide_social"
    ),

    path(
        "guide/psychoanalysis/",
        views.guide_psychoanalysis,
        name="guide_psychoanalysis"
    ),

    path(
        "guide/cognitive/",
        views.guide_cognitive,
        name="guide_cognitive"
    ),

    path(
        "guide/gestalt/",
        views.guide_gestalt,
        name="guide_gestalt"
    ),

    path(
        "guide/brain/",
        views.guide_brain,
        name="guide_brain"
    ),

    path(
        "guide/emotion-personality/",
        views.guide_emotion,
        name="guide_emotion"
    ),

    path(
        "guide/dreams/",
        views.guide_dreams,
        name="guide_dreams"
    ),

    path(
        "guide/mental-health/",
        views.guide_mental_health,
        name="guide_mental_health"
    ),

    path(
        "guide/humanistic/",
        views.guide_humanistic,
        name="guide_humanistic"
    ),

    path(
        "guide/development/",
        views.guide_development,
        name="guide_development"
    ),
]