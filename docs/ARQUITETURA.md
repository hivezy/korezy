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

Quando o usuário clicar em "Entrar", o aplicativo solicitará confirmação das credenciais, que o backend irá verificar no banco de dados e devolver ao aplicativo a situação daquele momento, podendo não efetuar o login por credenciais erradas ou efetuar o login, indo para o dashboard.

## Sessão

As credenciais que serão o ponto da sessão, será linkadas a credencial as informações de cada usuário.
O tempo de inatividade caso o aplicativo seja fechado, mas execução de 2º plano, será de 3 minutos, encerrando a sessão e solicitando a efetuação do login novamente.
Se o usuário selecionar "Sair", o aplicativo será desvinculado aquele login, voltando a tela login e aguardando um novo login.