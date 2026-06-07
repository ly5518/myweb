from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('insert/', views.insert, name='insert'),
    path('insert_data/', views.insert_data, name='insert_data'),
    path('query/', views.query, name='query'),
    path('query_get/', views.query_get, name='query_get'),
    path('count/', views.count, name='count'),
    path('exist/', views.exist, name='exist'),
    path('update/', views.update, name='update'),
    path('test/', views.test, name='test'),
    path('score_line/', views.score_line, name='score_line'),
    path('dynamic_data/', views.dynamic_data, name='dynamic_data'),
    path('get_mock_data/', views.get_mock_data, name='get_mock_data'),
    path('open_serial/', views.open_serial, name='open_serial'),
    path('close_serial/', views.close_serial, name='close_serial'),
    path('start_receive/', views.start_receive, name='start_receive'),
    path('stop_receive/', views.stop_receive, name='stop_receive'),
    path('get_sensor_data/', views.get_sensor_data, name='get_sensor_data'),
   ]
