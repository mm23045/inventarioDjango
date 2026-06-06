from django.urls import path
from .views import listaProductos, detalleProducto, productoPorCategoria, ProductoLista, ManejarProducto

urlpatterns = [
    path('productos/', listaProductos, name='lista_productos'),
    path('productos/<int:id>/', detalleProducto, name='detalle_producto'),
    path('productos/categoria/', productoPorCategoria, name='producto_por_categoria'),

    path('v2/productos/', ProductoLista.as_view(), name='lista_productos'),
    path('v2/productos/<int:pk>/', ManejarProducto.as_view(), name='detalle_producto'),
]
