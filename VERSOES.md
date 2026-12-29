# Versões do Iaih

| Versão | Data | Branch | Situação |
|---|---|---|---|
| Beta | 29/12/2026 | `beta-2026-12-29` (envio 7d57621) | Cópia válida da versão no ar. Não editar. |
| Teste com famílias v1 | 29/12/2026 | `teste-familias-v1` | Em aprovação, não publicada. |

## Teste com famílias v1
- Fim da missão 1: opinião da criança e "Chame o seu responsável", que pede o PIN.
- Tela do responsável com valor previsto de R$ 149, interesse sem cobrança e uma pergunta opcional.
- Registro opcional de data e hora das etapas (tabela `eventos`), com fila para falta de internet.
- Painel: aba Teste com o funil, filtros e contas de teste; links de convite por origem.
- Cadastro: celular opcional, 4º ao 6º ano. PIN pode ser refeito com a senha da conta.
- Saíram as opções que não funcionavam: resumo semanal, canal do WhatsApp e avisos.
- Legendas sincronizadas com a fala. Botão de escolas do site abre o WhatsApp.
- Privacidade atualizada, **pendente de revisão por advogado**.
- Banco: `banco/2026-12-29_teste_familias.sql`, já aplicado. Só acrescenta e é compatível com a beta.

## Como voltar para a beta
Na `main`, fazer um novo envio com o conteúdo de `beta-2026-12-29`:
`git checkout main && git pull && git rm -rq . && git checkout beta-2026-12-29 -- . && git commit -m "Volta para a beta de 29/12/2026" && git push`
Não forçar o histórico nem apagar as tabelas novas.
