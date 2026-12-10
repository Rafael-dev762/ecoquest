# 🌍 EcoQuest

Plataforma web gamificada desenvolvida em Python com Flask para incentivar hábitos sustentáveis diários e acompanhar o impacto climático coletivo.

**Autor:** Rafael Zanetti Codolo (`Rafael-dev762`)

---

## 🎯 Descrição do Projeto

As mudanças climáticas exigem transformações urgentes, mas muitas pessoas não sabem por onde começar ou acham que pequenas atitudes individuais têm pouco efeito.

O **EcoQuest** transforma ações sustentáveis do cotidiano em missões diárias com pontuação, níveis e uma **meta coletiva** que mostra o resultado conjunto da comunidade. Ele pode ser usado por estudantes, turmas escolares, grupos de amigos ou comunidades que queiram criar desafios ambientais colaborativos.

---

## ✨ Funções e Recursos

* **Autenticação de Usuários:** cadastro e login com senha criptografada (`Werkzeug`) para salvar o progresso individual de cada jogador.
* **Missões Diárias com Regra Anti-Repetição:** missões sustentáveis (economia de água, redução de plástico, energia e transporte sustentável) com bloqueio de conclusão duplicada no mesmo dia via banco de dados (`SQLAlchemy`).
* **Sistema de Níveis e Pontos:** ganho de pontos por missão concluída e progressão de nível automática conforme o jogador acumula pontos.
* **Cálculo de Impacto Ambiental e Meta Coletiva:** soma de pontos, estimativa de $\text{CO}_2$ evitado ($\text{kg}$) e água poupada ($\text{L}$), exibindo barra de progresso coletiva e ranking dos jogadores.

---

## 📸 Demonstrando Como o Projeto Funciona

> 💡 *Dica:* Tire capturas de tela (ou grave um GIF curto) do painel principal com a barra de meta coletiva, da lista de missões e do ranking de jogadores e adicione aqui, por exemplo:
> `![Tela principal do EcoQuest](screenshots/painel.png)`

Fluxo básico de uso:
1. O usuário cria uma conta ou faz login.
2. Acessa o painel com as **Missões de Hoje** e a **Meta Coletiva**.
3. Clica em **Concluir** em uma missão para ganhar pontos, subir de nível e atualizar os números de impacto e o ranking.

---

## ⚙️ Instalação e Uso

1. Clone o repositório e entre na pasta do projeto:
   ```bash
   git clone [https://github.com/Rafael-dev762/ecoquest.git](https://github.com/Rafael-dev762/ecoquest.git)
   cd ecoquest
