# design-grafico

Skill da suíte Tiagoworks para **design gráfico, direção de arte, identidade visual, tipografia, cor, pré-impressão, peças sociais e crítica visual** em PT-BR, entregando especificações mensuráveis (`px`, `mm`, `DPI`, `45 a 75 CPL` em corpo/texto corrido, contraste WCAG 2.1 + APCA `Lc`, `CMYK`) prontas para Canva, Figma, Adobe, gráfica ou direção de IA.

**Compactação e otimização de contexto:** esta skill usa carregamento progressivo sob demanda, mantendo o `SKILL.md` enxuto e abrindo referências apenas quando necessário, sem encher a janela de contexto.

## Estrutura de arquivos

Total: 20 arquivos (6 referências principais, 6 sub-referências, 3 templates, 1 script, SKILL.md, README.md, LICENSE e .gitignore).

```text
design-grafico/
├── SKILL.md                                                   # Roteador, 3 níveis e Agent Loop adaptativo
├── README.md                                                  # Visão geral, fronteiras e uso
├── LICENSE                                                    # Licença MIT e atribuições
├── .gitignore                                                 # Ignora cache Python e arquivos de sistema
├── references/                                                # 6 referências principais (uso diário)
│   ├── fundamentos-grid-e-composicao.md                       # Estilo Suíço, 7 grids, CRAP, F/Z, whitespace
│   ├── tipografia-e-ajustes-opticos.md                        # Pareamento, escala modular, 45 a 75 CPL, tríade e óptica
│   ├── cor-contraste-e-pre-impressao.md                       # 60-30-10, WCAG 2.1/APCA Lc, dark mode, pior pixel
│   ├── direcao-de-arte-e-identidade-visual.md                 # Vignelli, Gerstner, Lorenz, REO, Paul Rand
│   ├── pecas-sociais-carrosseis-e-thumbnails.md               # Dimensões/safe zones 2026, carrosséis, thumbs
│   ├── critica-e-anti-padroes-visuais.md                      # 5 testes rápidos, 16 AI Design Slop, rubrica
│   └── sub/                                                   # 6 sub-referências especializadas
│       ├── gestalt-hierarquia-e-economia-visual.md            # 7 leis Gestalt, Cânone 2:3:4:6, F/Z/Gutenberg
│       ├── pareamento-tipografico-e-microtipografia-avancada.md # Google Fonts, tracking/leading, OpenType, óptica
│       ├── teoria-da-cor-harmonias-e-acessibilidade.md        # 60-30-10, OKLCH, Itten/Goethe/Albers, WCAG/APCA
│       ├── pre-impressao-fechamento-e-briefings-de-peca.md    # sRGB/CMYK/Pantone, PDF/X, sangria, overprint, PPI
│       ├── prompts-de-composicao-e-direcao-para-ia.md         # Moldes espaço negativo, terços, headroom, séries
│       └── tecnicas-basicas-complementares.md                 # Ícones, logo 1 cor/16px, foto, sombras, gráficos, papel
├── templates/                                                 # 3 templates executáveis
│   ├── briefing-direcao-de-arte-5-camadas.md                  # História, Visual/Look, Execução, Variantes, Padrões
│   ├── sistema-de-identidade-visual.md                        # Brand Guidelines + tokens multi-meio
│   └── checklist-entrega-e-pre-impressao.md                   # Digital, Canva/Figma e gráfica
└── scripts/
    └── design_check.py                                        # Validador stdlib (WCAG 2.1 + APCA Lc, CMYK, escala, AR)
```

## Níveis e fronteiras

- **Níveis:** 1) Direto (ajuste rápido, paleta, fontes, contraste ou auditoria pontual); 2) Peça Única (post, capa, thumbnail, pôster ou anúncio); 3) Sistema / Multi-etapa (carrossel multi-slide, campanha multi-formato, brandbook/identidade visual ou fechamento gráfico CMYK).
- **Legibilidade tipográfica:** referência de `45 a 75 CPL (corpo/texto corrido)` para garantir conforto de leitura entre digital e impresso.
- **Fora do escopo:** código web (`sites-e-apps`), diagramas SVG (`diagrama-svg`), roteiros de vídeo curto (`roteiro-curto`), estratégia editorial/copy IG (`insta-conteudo`) e fotos hiper-realistas casuais (`foto-real`).

## Validação via script

`scripts/design_check.py` (Python 3 stdlib, zero dependências) valida **WCAG 2.1 + APCA `Lc` nativo**, **CMYK** (tinta total/TIC), **escala modular** e **proporção/AR**:

```bash
python3 scripts/design_check.py --help
python3 scripts/design_check.py contrast "#141416" "#FAF9F6"
python3 scripts/design_check.py cmyk 40 30 30 100 --usage large-area
python3 scripts/design_check.py scale 16 1.25 --steps -1 0 1 2 3 4
python3 scripts/design_check.py ratio 1080 1350 --format ig-feed-4-5
```

## Licença

Licença **MIT**, `Copyright (c) 2026 Tiagoworks`. Consulte `LICENSE`.
