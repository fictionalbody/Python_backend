from rest_framework.routers import DefaultRouter

from .views import GroupViewSet, MembershipViewSet, PostViewSet

router = DefaultRouter()
router.register(r"groups", GroupViewSet, basename="groups")
router.register(r"posts", PostViewSet, basename="posts")
router.register(r"memberships", MembershipViewSet, basename="memberships")
urlpatterns = router.urls
