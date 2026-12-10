from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from setlistApp import views
from setlistApp.api_views import BandaViewSet, TarifaViewSet, TicketReproduccionViewSet

# Router automático para los endpoints CRUD de la API RESTful
router = DefaultRouter()
router.register(r'bandas', BandaViewSet, basename='api-bandas')
router.register(r'tarifas', TarifaViewSet, basename='api-tarifas')
router.register(r'tickets', TicketReproduccionViewSet, basename='api-tickets')

urlpatterns = [
    # --- RUTAS API RESTFUL (EVALUACIÓN SUMATIVA 4) ---
    path('api/', include(router.urls)),

    # Autenticación JWT (Access y Refresh Token)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Documentación Interactiva Swagger / OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # --- RUTAS APLICACIÓN WEB (EVALUACIÓN SUMATIVA 3) ---
    # Inicio y Redirección
    path('', views.dashboard_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # Autenticación y Registro
    path('login/', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('logout/', views.logout_view, name='logout'),

    # Recuperación de Contraseña mediante Código de Seguridad (OTP)
    path('recuperar/', views.recuperar_solicitar_view, name='password_reset'),
    path('recuperar/verificar/', views.recuperar_verificar_view, name='recuperar_verificar'),

    # Mantenedor 1: Bandas
    path('bandas/', views.lista_bandas, name='bandas_lista'),
    path('bandas/crear/', views.crear_banda, name='crear_banda'),
    path('bandas/editar/<int:pk>/', views.editar_banda, name='editar_banda'),
    path('bandas/eliminar/<int:pk>/', views.eliminar_banda, name='eliminar_banda'),

    # Mantenedor 2: Tarifas
    path('tarifas/', views.lista_tarifas, name='tarifas_lista'),
    path('tarifas/crear/', views.crear_tarifa, name='crear_tarifa'),
    path('tarifas/editar/<int:pk>/', views.editar_tarifa, name='editar_tarifa'),
    path('tarifas/eliminar/<int:pk>/', views.eliminar_tarifa, name='eliminar_tarifa'),

    # Transacción Operacional
    path('transacciones/ticket/', views.transaccion_ticket, name='transaccion_ticket'),

    # Canciones asociadas a una Banda
    path('bandas/<int:pk>/canciones/', views.detalle_canciones_banda, name='detalle_canciones_banda'),
    path('canciones/eliminar/<int:pk>/', views.eliminar_cancion, name='eliminar_cancion'),

    # Crear Género / Estilo
    path('estilos/crear/', views.crear_estilo, name='crear_estilo'),
]