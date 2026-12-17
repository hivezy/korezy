# Korezy

- Desenvolvido por Hivezy

## Componentes e Responsabilidades

### Frontend

Mostrará as informações, estrutura e identidade visual.

### Backend

Determinará as regras e lógicas que o aplicativo pedir.

### Banco de Dados

Guardará informações que o usuário informar e credenciais de login.

## Fluxo de Login

Quando o usuário clicar em "Entrar", o aplicativo solicitará confirmação das credenciais, que o backend irá verificar no banco de dados e devolver ao aplicativo a situação daquele momento, podendo não efetuar o login por credenciais erradas ou efetuar o login, indo para o dashboard, onde o backend verificará o banco de dados e devolverá a frontend para vizualização, caso não haja dados, o aplicativo mostrará "Inventário inicial pendente".

## Sessão

Após validação das credenciais, o backend criará a sessão vinculada entre aplicativo e banco de dados e entregará um identificador ao aplicativo.
O tempo de inatividade caso o aplicativo seja fechado, seja continuando minimizado, rodando em 2º plano ou fechado completamente, será de 180 segundos, a partir da minimização, fechado completamente ou ao ir para segundo plano, encerrando a sessão e solicitando a efetuação do login novamente. O aplicativo usará o identificador feito pelo backend no início da sessão para consultar a validade da sessão.
Se o usuário selecionar "Sair", o aplicativo será desvinculado aquele login, onde o backend invalidará a sessão e o aplicativo apagará o identificador, voltando a tela login e aguardando um novo login.

## Estratégia Multiplataforma

Korezy sendo um aplicativo tanto para o Windows, quanto para o Android, será utilizado uma base de código para ambos, reaproveitando as telas e parte da lógica e podendo testar o comportamentoem cada plataforma.
O Korezy será desenvolvido em Flutter, com a linguagem Dart. Os aplicativos Windows e Android compartilharão as telas e a lógica do cliente. Cada versão será testada na sua plataforma, incluindo o comportamento ao minimizar, ir para segundo plano e reabrir o aplicativo.