from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import include, path

from EntrepriseApp.profile_views import delete_account, profile
from EntrepriseApp.views import register
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from ExpeditionApp.api_views import ExpeditionViewSet
from OffreApp.api_views import OffreViewSet
from VehiculeApp.api_views import VehiculeViewSet
from .views import HomeView

router = DefaultRouter()
router.register('expeditions', ExpeditionViewSet)
router.register('vehicules', VehiculeViewSet)
router.register('offres', OffreViewSet)


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('admin/', admin.site.urls),
    path('connexion/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('deconnexion/', LogoutView.as_view(), name='logout'),
    path('inscription/', register, name='register'),
    path('profil/', profile, name='profile'),
    path('profil/supprimer/', delete_account, name='delete_account'),
    path('expedition/', include('ExpeditionApp.urls')),
    path('vehicules/', include('VehiculeApp.urls')),
    path('entreprises/', include('EntrepriseApp.urls')),
    path('offres/', include('OffreApp.urls')),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/token/', obtain_auth_token),
    path('api/auth/jwt/', TokenObtainPairView.as_view()),
    path('api/auth/jwt/refresh/', TokenRefreshView.as_view()),
]
