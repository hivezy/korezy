# Korezy

- Desenvolvido por Hivezy

## Objetivo

Este sistema tem como objetivo, de forma responsiva e com lógica de sistema ERP e controle de estoque, fazer o controle de mantimentos e utensílios de necessidade básica mais fácil e de forma direta e intuitiva, diminuindo possíveis esquecimentos do que se tem e do que falta e dando visibilidade ao que está acabando, tendo em vista a curva ABC inclusa em sua lógica.

## Escopo inicial

Um software de Windows (.exe) e aplicativo de Android (.apk), conectados a um login com acesso por Wi-Fi e/ou dados móveis e dados compartilhados na nuvem. Onde o usuário entrará no software, tanto no Windows quanto no Android, conectados a um único login com dashboard intuitivo e de fácil entendimento, com de visualizações de estoque real, entradas e saídas de mantimentos e utensílios de necessidade básica cadastrados, além de seus cadastros únicos, se adaptando a casa de cada usuário, contando com processos de conferência e validação de inventário real.
Mostrando inicialmente um "Inventário Inicial Pendente" para que os indicadores e números sejam preenchidos conforme a disponibilização dos dados por parte do usuário.
Como possíveis atualizações podemos colocar acesso a preços e estoque de mercados próximos para listagem de compras e simulações de gastos, possibilitando a realização de compras dentro do próprio sistema mais tarde.

## Primeiro Ciclo

Ao abrir o software o usuário cairá na tela de login para validação pessoal, ao efetuar o login, o sistema deverá se conectar diretamente ao banco de dados e a frontend puxar as informações ilustradas no dashboard, sendo que a primeira vez irá mostrar algo como "Inventário Inicial Pendente" por não ter dados e os indicadores e números serão preenchidos conforme dados disponibilizados, dono da primeira tela após login, com ajuda do backend para cálculos e possíveis formas de melhorar tal gestão, onde o aplicativo solicita os dados, o backend consulta o banco de dados e devolve as informações, onde o sistema mostra no painel. Ao sair e fechar o programa e reabri-lo imediatamente, ele abrirá normalmente diretamente no dashboard, mas se reabrir depois de determinado tempo, o usuário deverá fazer o login novamente.
O dashboard deverá mostrar o que tem na casa, quais itens estão com estoque crítico, quais itens tiveram maior giro de estoque, a curva ABC realizada pelo software com seus produtos em categorias da curva, entre outras coisas.
