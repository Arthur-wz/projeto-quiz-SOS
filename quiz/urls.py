
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("ranking/", views.ranking, name="ranking"),
    path("perfil/", views.perfil, name="perfil"),
    path("criar-usuario/", views.criar_usuario, name="criar_usuario"),

    path("kahoot/", views.kahoot_inicio, name="kahoot_inicio"),
    path("kahoot/criar/", views.criar_sala_kahoot, name="criar_sala_kahoot"),
    path("kahoot/entrar/", views.entrar_sala_kahoot, name="entrar_sala_kahoot"),
    path("kahoot/sala/&lt;str:codigo&gt;/", views.sala_kahoot, name="sala_kahoot"),
    path("kahoot/sala/&lt;str:codigo&gt;/editar/", views.editar_sala_kahoot, name="editar_sala_kahoot"),
    path("kahoot/sala/&lt;str:codigo&gt;/excluir/", views.excluir_sala_kahoot, name="excluir_sala_kahoot"),
    path(
        "kahoot/sala/&lt;str:codigo&gt;/perguntas/",
        views.gerenciar_perguntas_kahoot,
        name="gerenciar_perguntas_kahoot",
    ),
    path(
        "kahoot/sala/&lt;str:codigo&gt;/perguntas/criar/",
        views.criar_pergunta_personalizada_kahoot,
        name="criar_pergunta_personalizada_kahoot",
    ),
    path(
        "kahoot/sala/&lt;str:codigo&gt;/perguntas/&lt;int:pergunta_id&gt;/excluir/",
        views.excluir_pergunta_personalizada_kahoot,
        name="excluir_pergunta_personalizada_kahoot",
    ),
    path("kahoot/sala/&lt;str:codigo&gt;/iniciar/", views.iniciar_sala_kahoot, name="iniciar_sala_kahoot"),
    path("kahoot/sala/&lt;str:codigo&gt;/avancar/", views.avancar_rodada_kahoot, name="avancar_rodada_kahoot"),
    path("kahoot/sala/&lt;str:codigo&gt;/responder/", views.responder_kahoot, name="responder_kahoot"),

    path("temas/", views.temas, name="temas"),
    path("temas/&lt;slug:slug&gt;/ativar/", views.ativar_tema, name="ativar_tema"),

    path("iniciar-partida/", views.iniciar_partida, name="iniciar_partida"),
    path("jogo/iniciar/", views.iniciar_partida, name="iniciar_jogo"),
    path("continuar-partida/", views.continuar_partida, name="continuar_partida"),
    path("reiniciar-partida/", views.reiniciar_partida, name="reiniciar_partida"),
    path("jogo/", views.jogo, name="jogo"),
    path("resultado/", views.resultado, name="resultado"),
]
