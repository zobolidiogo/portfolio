# Pergaminho — Portfólio Pessoal (`zobolidiogo.com`)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SEO & Schema.org](https://img.shields.io/badge/JSON--LD_&_SEO-0F766E?style=for-the-badge&logo=google&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=for-the-badge&logo=github&logoColor=white)

Portfólio pessoal desenvolvido em **Vanilla Web (HTML5, CSS3 e JavaScript puro)** com identidade visual inspirada em pergaminhos, manuscritos e arquivos históricos, apresentando minha trajetória profissional, formação acadêmica, projetos de engenharia/dados e certificações.

🔗 **Acesse em produção:** [zobolidiogo.com](https://zobolidiogo.com/)

---

## O Desafio

Construir um portfólio pessoal autoral, rápido e 100% responsivo sem depender de frameworks ou bibliotecas pesadas de UI, combinando uma estética editorial vintage (paleta de pergaminho, ouro envelhecido e tipografia serifada clássica) com boas práticas modernas de engenharia front-end, acessibilidade, SEO técnico e dados estruturados.

---

## A Solução

Uma aplicação estática leve, servida via GitHub Pages com domínio customizado (`CNAME`) e otimizada para indexação e compartilhamento:

- **Identidade Visual & Sistema de Design:** Variáveis CSS customizadas (`:root`) controlando paleta cromática (`--bg`, `--bone`, `--gold`, `--moss`), tipografia combinando *Cormorant Garamond*, *EB Garamond* e *JetBrains Mono*, partículas sutis de ambiente (`.dust`) e cartões estilo dossiê/manuscrito.
- **Interatividade Nativa sem Dependências:** Manipulação direta de DOM para navegação responsiva, animações progressivas via `IntersectionObserver`, linha do tempo dinâmica de promoções e modal acessível para visualização de diplomas.
- **SEO Técnico & Dados Estruturados:** Metatags Open Graph e Twitter Cards completas, `robots.txt`, `sitemap.xml` e marcação semântica **Schema.org (`ProfilePage` / `Person`)** em JSON-LD.

---

## Arquitetura do Projeto

```mermaid
flowchart TD

subgraph group_portfolio["Conteúdo & Estrutura (index.html)"]
  node_site["Seções do Portfólio<br/>[index.html]"]
  node_education["Experiências & Formação<br/>[index.html]"]
  node_projects["Projetos & Habilidades<br/>[index.html]"]
  node_credentials["Diplomas & Certificações<br/>[index.html]"]
  node_contact["Canais & Formulário<br/>[index.html]"]
end

subgraph group_experience["Camada Visual (style.css)"]
  node_presentation["Design System & Responsividade<br/>[style.css]"]
end

subgraph group_interaction["Comportamento & DOM (script.js)"]
  node_navigation["Navegação & Menu Mobile<br/>[script.js]"]
  node_scroll_ui["Navbar Dinâmica & Voltar ao Topo<br/>[script.js]"]
  node_career_connector["Conector de Promoção<br/>[script.js]"]
  node_reveal["Animações Reveal (Observer)<br/>[script.js]"]
  node_document_modal["Modal Visualizador de Diplomas<br/>[script.js]"]
end

node_visitor(("Visitante"))

node_visitor -->|"navega"| node_site
node_site -->|"apresenta"| node_education
node_site -->|"apresenta"| node_projects
node_site -->|"apresenta"| node_credentials
node_site -->|"apresenta"| node_contact
node_site -.->|"estilizado por"| node_presentation
node_site -->|"controlado por"| node_navigation
node_navigation -->|"alterna menu"| node_site
node_scroll_ui -->|"atualiza no scroll"| node_site
node_career_connector -.->|"conecta cargos consecutivos"| node_education
node_reveal -->|"revela elementos"| node_site
node_document_modal -.->|"abre documento em modal"| node_credentials
```

---

## Funcionalidades Principais

### Estrutura & Seções (`index.html`)

- **Início (Hero & Dossiê):** Apresentação profissional, retrato emoldurado, links diretos e painel resumo estilo arquivo com localização, área de atuação e status.
- **Experiências Profissionais:** Histórico detalhado de atuação técnica (Suporte N2, Suporte N1 e Análise de E-commerce) com tags de stack e ferramentas.
- **Formação Acadêmica:** Linha do tempo cronológica cobrindo graduação, formações técnicas, especializações e certificações de longo prazo, com suporte a trilhas compostas (`.t-program`).
- **Habilidades Técnicas & Idiomas:** Agrupamento por domínios (*Integrações & Sustentação*, *Infraestrutura & Cloud*, *Desenvolvimento & Web*, *Dados & BI*), soft skills e barras de proficiência em idiomas.
- **Projetos em Destaque:** Vitrine dividida entre **Infraestrutura, APIs & Engenharia** e **Dados, Business Intelligence & Modelagem**, com links diretos para código-fonte e demos.
- **Diplomas & Certificações:** Cards com links de autenticação oficial externa e visualização interna de diplomas.
- **Canais de Contato:** Links diretos (E-mail, GitHub, LinkedIn, WhatsApp) e formulário integrado via **Formspree**.

### Comportamento Dinâmico (`script.js`)

- **Conector Automático de Promoção:** Inspeciona cards consecutivos em `#expList` via `data-company`; quando identifica progressão na mesma empresa, injeta automaticamente o conector visual (`Promovido de [Cargo Anterior] para [Cargo Atual]`).
- **Animações Performáticas (`IntersectionObserver`):** Revelação suave dos elementos `.reveal` conforme entram na viewport, desconectando o observador após a exibição para economizar recursos.
- **Modal de Documentos Acessível:** Exibe diplomas em alta resolução (`[data-doc]`) com bloqueio de scroll no `body`, fechamento por backdrop, botão dedicado ou tecla `Escape`, e atributos ARIA (`role="dialog"`, `aria-modal="true"`).
- **Acessibilidade & Preferências do Sistema:** Suporte a `:focus-visible` em todos os controles interativos e respeito nativo a `@media (prefers-reduced-motion: reduce)`.

---

## Estrutura de Arquivos

```txt
portfolio/
├── index.html       # Estrutura semântica, SEO, Open Graph e JSON-LD (Schema.org)
├── style.css        # Design system vintage, grid responsivo e animações
├── script.js        # Interatividade DOM, IntersectionObserver, conector de carreira e modal
├── CNAME            # Configuração de domínio customizado (zobolidiogo.com)
├── robots.txt       # Diretrizes de rastreamento para buscadores
├── sitemap.xml      # Mapa XML para indexação SEO
├── README.md        # Documentação do repositório
└── assets/          # Retrato, favicons, screenshots de projetos e diplomas
```

---

## Como Executar Localmente

Como o projeto utiliza apenas tecnologias web nativas (sem etapa de build), basta servir os arquivos estáticos localmente:

### 1. Clone o repositório

```bash
git clone [https://github.com/zobolidiogo/portfolio.git](https://github.com/zobolidiogo/portfolio.git)
cd portfolio
```

### 2. Inicie um servidor local

Usando Python:

```bash
python -m http.server 8000
```

Ou via extensão **Live Server** no VS Code, e acesse `http://localhost:8000` no navegador.

---

## Tecnologias Utilizadas

- **Core:** HTML5 Semântico, CSS3 (Custom Properties, Grid, Flexbox), JavaScript (ES6+)
- **Tipografia & Ícones:** Google Fonts (*Cormorant Garamond*, *EB Garamond*, *JetBrains Mono*), Bootstrap Icons
- **SEO & Analytics:** Schema.org (`JSON-LD`), Open Graph, Google Analytics 4 (`gtag.js`)
- **Integrações & Hospedagem:** Formspree (formulário de contato), GitHub Pages + DNS customizado (`zobolidiogo.com`)

---

## Contato

**Diogo Zoboli**

- Portfólio: [zobolidiogo.com](https://zobolidiogo.com/)
- GitHub: [github.com/zobolidiogo](https://github.com/zobolidiogo)
- LinkedIn: [linkedin.com/in/zobolidiogo](https://linkedin.com/in/zobolidiogo)

---

⭐ Caso tenha gostado do projeto, considere deixar uma estrela no repositório.
