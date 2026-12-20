
# Fundamentos de Segurança da Informação

## 1. Vulnerabilidade, ameaça e risco

**Vulnerabilidade:** falha ou fraqueza em um sistema, aplicação ou configuração que pode ser explorada.

Exemplo: uma aplicação que utiliza consultas SQL sem parâmetros.

**Ameaça:** situação, evento ou agente capaz de explorar uma vulnerabilidade e causar danos.

Exemplo: uma pessoa tentando explorar uma falha de SQL Injection.

**Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e causar algum impacto.

O risco deve considerar a probabilidade de ocorrência e a gravidade das consequências.

## 2. Tríade CID

A tríade CID representa três princípios fundamentais da segurança da informação.

- **Confidencialidade:** garante que informações sejam acessadas somente por pessoas autorizadas.
- **Integridade:** garante que os dados não sejam modificados indevidamente.
- **Disponibilidade:** garante que sistemas e informações estejam acessíveis quando necessário.

Exemplos de violações:

- Confidencialidade: exposição de senhas de usuários.
- Integridade: alteração não autorizada de informações.
- Disponibilidade: indisponibilidade de um servidor após um ataque.

## 3. Principais vulnerabilidades

Algumas vulnerabilidades comuns encontradas em aplicações e infraestruturas:

- SQL Injection: manipulação de consultas SQL por meio de entradas não tratadas adequadamente.
- Cross-Site Scripting (XSS): execução de scripts maliciosos no navegador de usuários.
- Senhas fracas: utilização de credenciais fáceis de descobrir.
- Configurações inseguras: serviços, permissões ou componentes configurados incorretamente.
- Software desatualizado: utilização de versões com vulnerabilidades conhecidas.
- Controle de acesso inadequado: permissões concedidas incorretamente.

## 4. Avaliação de riscos

A análise de riscos deve considerar:

- **Impacto:** consequência que a exploração pode causar.
- **Probabilidade:** possibilidade de a ameaça explorar a vulnerabilidade.
- **Severidade:** classificação da gravidade do risco.

Classificação de severidade:

- Crítica: pode causar danos muito graves.
- Alta: pode comprometer informações ou serviços importantes.
- Média: apresenta riscos relevantes, mas com impacto mais limitado.
- Baixa: apresenta impacto reduzido.

A classificação deve considerar o contexto do ambiente analisado.

## 5. Boas práticas de segurança

- Utilizar senhas fortes e armazenamento seguro de credenciais.
- Manter sistemas e aplicações atualizados.
- Aplicar o princípio do menor privilégio.
- Utilizar autenticação multifator quando possível.
- Validar e tratar entradas fornecidas pelos usuários.
- Utilizar consultas SQL parametrizadas.
- Configurar corretamente permissões de arquivos e serviços.
- Realizar backups periódicos e protegidos.
- Monitorar eventos e registros de segurança.
- Realizar avaliações periódicas de vulnerabilidades.

## 6. Referências de segurança

O agente pode utilizar as seguintes referências durante suas análises:

- **MITRE ATT&CK:** base de conhecimento sobre táticas e técnicas utilizadas em ataques cibernéticos.
- **CWE:** catálogo de categorias de fraquezas de software.
- **OWASP:** organização e materiais de referência sobre segurança de aplicações web.

As referências devem ser utilizadas somente quando forem pertinentes ao cenário analisado.
