import json

from django.shortcuts import redirect, render
from django.views import View

TEMA_CLARO = 'light'
TEMA_ESCURO = 'dark'
CHAVE_SESSAO_TEMA = 'tema'


class AlternarTemaView(View):
    """Alterna o tema (claro/escuro) e guarda a preferência na sessão."""

    template_name = 'components/botao_tema.html'
    http_method_names = ['post']

    def post(self, request):
        tema_atual = request.session.get(CHAVE_SESSAO_TEMA, TEMA_CLARO)
        novo_tema = TEMA_CLARO if tema_atual == TEMA_ESCURO else TEMA_ESCURO
        request.session[CHAVE_SESSAO_TEMA] = novo_tema

        response = render(request, self.template_name, {'TEMA': novo_tema})
        # Dispara um evento no cliente para atualizar o atributo data-theme do <html>.
        response['HX-Trigger'] = json.dumps({'temaAlterado': {'tema': novo_tema}})
        return response
