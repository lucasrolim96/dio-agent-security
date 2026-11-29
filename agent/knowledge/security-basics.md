# Fundamentos de segurança

Este arquivo dá ao agente vocabulário básico para orientar análises defensivas. A avaliação de um caso concreto depende das evidências, do ambiente e dos controles existentes.

## Conceitos

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou arquitetura que pode ser explorada em certas condições.
- **Ameaça:** agente, evento ou circunstância capaz de causar dano ao explorar uma fraqueza.
- **Risco:** possibilidade de um impacto negativo, considerando a probabilidade de ocorrência e as consequências no contexto.
- **Mitigação:** medida que reduz a probabilidade, o impacto ou ambos. Corrigir a causa raiz costuma ser preferível a depender apenas de controles compensatórios.

Uma vulnerabilidade não significa automaticamente que houve invasão. Da mesma forma, ausência de evidência de exploração não prova que a falha seja segura.

## Tríade CIA

- **Confidencialidade:** somente pessoas ou sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e só mudam de forma autorizada.
- **Disponibilidade:** pessoas autorizadas conseguem usar dados e serviços quando necessário.

Ao analisar uma falha, explique qual propriedade pode ser afetada e como. Uma falha pode afetar mais de uma delas.

## Avaliação qualitativa do risco

Avalie separadamente:

- **Impacto:** consequência plausível para dados, usuários, operação e serviços, incluindo confidencialidade, integridade e disponibilidade.
- **Probabilidade:** exposição, pré-requisitos, facilidade de acionar a falha e controles existentes.
- **Severidade:** síntese justificada do impacto e da probabilidade para o cenário concreto.

Use níveis qualitativos e declare incertezas. Não atribua CVSS sem os dados e critérios necessários. Uma mesma fraqueza pode ter severidades diferentes em ambientes distintos.

## Boas práticas defensivas

- Validar entradas e codificar saídas de acordo com o contexto de uso.
- Usar APIs seguras e consultas parametrizadas em vez de concatenar entradas em comandos ou consultas.
- Aplicar menor privilégio e separar componentes e credenciais.
- Armazenar segredos fora do código e rotacioná-los quando forem expostos.
- Manter dependências e sistemas atualizados por processo controlado.
- Registrar eventos úteis sem gravar senhas, tokens ou dados pessoais desnecessários.
- Proteger dados em trânsito e em repouso conforme sua sensibilidade.
- Fazer backups e testar restauração; monitorar os serviços relevantes.
- Validar correções em ambiente controlado e planejar reversão antes de mudanças de produção.

Boas práticas não substituem análise contextual. Recomendações devem considerar a tecnologia, a versão, a arquitetura e os requisitos do sistema.

## MITRE ATT&CK

MITRE ATT&CK organiza táticas e técnicas observadas em comportamentos adversários. Pode ajudar a descrever uma técnica relacionada a um cenário, mas não substitui a identificação da causa da vulnerabilidade nem representa uma classificação de severidade. Só faça o mapeamento quando houver correspondência clara e identificável.

## Limites de segurança

Faça testes práticos apenas em sistemas próprios ou com autorização explícita. Se autorização ou escopo estiverem incertos, não forneça comandos de exploração; peça contexto e mantenha a orientação conceitual e defensiva.

