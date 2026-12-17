# Korezy

- Desenvolvido por Hivezy

## Objetivo

Este sistema tem como objetivo, de forma responsiva e com lógica de sistema ERP e controle de estoque, fazer o controle de mantimentos e utensílios de necessidade básica mais fácil e de forma direta e intuitiva, diminuindo possíveis esquecimentos do que se tem e do que falta e dando visibilidade ao que está acabando, tendo em vista a curva ABC inclusa em sua lógica.

## Escopo Inicial

Um software de Windows (.exe) e aplicativo de Android (.apk), conectados a um login com acesso por Wi-Fi e/ou dados móveis e dados compartilhados na nuvem. Onde o usuário entrará no software, tanto no Windows quanto no Android, conectados a um único login com dashboard intuitivo e de fácil entendimento, com de visualizações de estoque real, entradas e saídas de mantimentos e utensílios de necessidade básica cadastrados, além de seus cadastros únicos, se adaptando a casa de cada usuário, contando com processos de conferência e validação de inventário real.
Mostrando inicialmente um "Inventário Inicial Pendente" para que os indicadores e números sejam preenchidos conforme a disponibilização dos dados por parte do usuário.
Como possíveis atualizações podemos colocar acesso a preços e estoque de mercados próximos para listagem de compras e simulações de gastos, possibilitando a realização de compras dentro do próprio sistema mais tarde.

## Primeiro Ciclo

Ao abrir o software o usuário cairá na tela de login para validação pessoal, ao efetuar o login, o sistema solicitará ao backend uma conexão com o banco de dados, onde será devolvido a frontend puxar as informações ilustradas no dashboard, sendo que a primeira vez irá mostrar algo como "Inventário Inicial Pendente" por não ter dados e os indicadores e números serão preenchidos conforme dados disponibilizados, dono da primeira tela após login, com ajuda do backend para cálculos e possíveis formas de melhorar tal gestão, onde o aplicativo solicita os dados, o backend consulta o banco de dados e devolve as informações, onde o sistema mostra no painel. Ao fechar sem selecionar sair o programa e reabri-lo imediatamente, ele abrirá normalmente diretamente no dashboard, mas se reabrir depois de determinado tempo, o usuário deverá fazer o login novamente.
O dashboard deverá mostrar o que tem na casa, quais itens estão com estoque crítico, quais itens tiveram maior giro de estoque, a curva ABC realizada pelo software com seus produtos em categorias da curva, entre outras coisas.

## Critérios de Aceitação do Primeiro Ciclo

### Abrir sem sessão

- Tela de Login, com acesso a efetuação de login;
- Campos e botões para informar credenciais e selecionar "Entrar" ou "Criar Login", entrando em suas respectivas telas.

### Login válido

- Dado que estou na tela de login e tenho credenciais válidas;
- Quando informo minhas credenciais e seleciono “Entrar”;
- Então o aplicativo abre o painel e exibe “Inventário inicial pendente”.

### Login ou senha incorreta

- Mostrar e apresentar que ou o login ou a senha estão erradas;
- Continuar na tela de login;
- Mostrar "Esqueceu Login/Senha?" como botão clicável após três digitações erradas, e ao clicar, abrir sua respectiva interface também.

### Perda de conexão durante login

- O Korezy ficará atento com a conexão em todo o tempo de uso;
- Se identificar que está sem conexão, mostrar na parte inferior (Android) e superior (Windows) que o usuário está offline;
- Se identificar enquanto está logando, ele mostrará em pop-up que foi interrompido por falta de conexão e continuará na tela login.
- Se o Korezy identificar rede, mostrar que ficou online novamente e remover a notificação.

### Fechar e reabrir

- Se a sessão ainda estiver válida, o aplicativo abre no dashboard;
- O tempo de inatividade caso o aplicativo seja fechado, seja continuando minimizado, rodando em 2º plano ou fechado completamente, será de 180 segundos, a partir da minimização ou fechado completamente ou ao ir para segundo plano, encerrando a sessão e solicitando a efetuação do login novamente.
- Caso a sessão esteja inválida, volta a tela de login.

### Selecionar "Sair"

- Ao selecionar sair, volta a tela de login;
- Após a seleção, se fechar o Korezy e abri-lo, mesmo que imediatamente, abrir na tela de login.