from rest_framework.routers import DefaultRouter
from .views import CitaViewSet
from .views import SucursalViewSet
from .views import SucursalViewSet, BoxViewSet, ProfesionalViewSet

router = DefaultRouter()
router.register(r'citas', CitaViewSet)
router.register(r'sucursales', SucursalViewSet)
router.register(r'boxes', BoxViewSet)
router.register(r'profesionales', ProfesionalViewSet)

urlpatterns = router.urls
