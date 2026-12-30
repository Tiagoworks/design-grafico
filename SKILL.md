---
name: design-grafico
description: "Skill Design Gráfico e Direção de Arte: projeta, especifica e critica peças visuais, identidade visual, direção de arte, grids, tipografia, microtipografia, sistemas de cor, contraste WCAG/APCA, pré-impressão CMYK, carrosséis, thumbnails e templates executáveis para Canva, Figma, Photoshop ou IA. Acione ao pedir direção de arte, paleta, pareamento de fontes, grid, safe zones 2026, briefing visual, brandbook, logo, fechamento de arquivo para gráfica ou auditoria crítica de arte. Não use para código web/HTML/CSS (sites-e-apps), diagramas SVG técnicos (diagrama-svg), roteiros de vídeo (roteiro-curto), estratégia editorial de Instagram (insta-conteudo), vídeos MP4/overlays por código (video-code) nem prompts de fotos realistas casuais (foto-real)."
---

# Design Gráfico e Direção de Arte

Transforme objetivo de comunicação em especificações visuais mensuráveis (`px`, `mm`, `DPI`, `CPL`, contraste, `CMYK`) e instruções positivas prontas para Canva, Figma, Adobe (Photoshop, Illustrator, InDesign) ou direção de arte para IA.

**Idioma e forma:** escreva em PT-BR técnico e direto, convertendo adjetivos vagos em parâmetros reais (ex.: troque `"clean e moderno"` por `"fundo #FAF9F6, 35% whitespace ativo, 1 sans em 400/700, divisores 1 px #EAE6DF"`).

## 1. Classificação por nível de input

Classifique o pedido na entrada em um único nível para definir etapas, profundidade e loop de validação:

| Nível | Quando usar | Fluxo e entrega mínima | Referências iniciais |
| :--- | :--- | :--- | :--- |
| **Nível 1: Direto** | Ajuste rápido, paleta `60-30-10`, par de fontes, checagem de contraste/safe zone ou auditoria pontual | Execução direta em 1 passada com parâmetros reais + validação em `scripts/design_check.py` | Arquivo temático do pedido (`tipografia-e-ajustes-opticos.md`, `cor-contraste-e-pre-impressao.md` ou `critica-e-anti-padroes-visuais.md`) |
| **Nível 2: Peça única** | Post isolado, capa, thumbnail, pôster ou anúncio único | Mini-direção (*"como X, não como Y"*), 3 etapas (formato/safe zone, hierarquia, cor/tipografia) + loop de validação numérica | `pecas-sociais-carrosseis-e-thumbnails.md` (digital) ou `fundamentos-grid-e-composicao.md` + `critica-e-anti-padroes-visuais.md` |
| **Nível 3: Sistema / Multi-etapa** | Carrossel multi-slide, campanha multi-formato, brandbook/identidade visual ou fechamento gráfico CMYK | 5 etapas reais completas, gate binário `PASS`/`CORRIGIR`, `design_check.py` e rubrica `>= 8.5/10` (teto de 3 rodadas) | `templates/briefing-direcao-de-arte-5-camadas.md` ou `templates/sistema-de-identidade-visual.md`, `cor-contraste-e-pre-impressao.md`, `templates/checklist-entrega-e-pre-impressao.md` |

## 2. Mapa de carregamento progressivo

Abra os arquivos do nível escolhido e puxe referências ou sub-referências sob demanda (sem teto fixo).

| Arquivo | Quando abrir | O que você encontra lá dentro |
| :--- | :--- | :--- |
| `references/fundamentos-grid-e-composicao.md` | Ao estruturar layout, escolher grid/colunas/margens, aplicar CRAP, hierarquia F/Z ou alinhamento de leitura. | Estilo Suíço, 7 grids, CRAP, ponto focal (3s), alinhamento à esquerda (`> 2` a `3` linhas), whitespace `30%` a `40%`, proporção travada, gaze direction e layer stacking |
| `references/tipografia-e-ajustes-opticos.md` | Ao definir pareamento, escala modular (`1.125` a `1.618`), `CPL`, `Leading -> Tracking -> Kerning` ou óptica básica. | Pareamento (1 a 2 famílias), escala modular, `45` a `75 CPL`, leading `1.40x` a `1.65x`, proporção `100%` X/Y, caixa mista vs. `ALL CAPS`, tríade espacial e óptica básica |
| `references/cor-contraste-e-pre-impressao.md` | Ao definir paleta `60-30-10`, validar WCAG AA/APCA, resolver texto sobre foto ou calibrar dark mode. | `60-30-10`, neutros tintados, zero vibração óptica, WCAG 2.1 AA + APCA `Lc`, daltonismo, dark mode sem halation, pior pixel (scrim + `2%` a `3%` ruído) e resumo `sRGB`/CMYK |
| `references/direcao-de-arte-e-identidade-visual.md` | Ao criar/redesenhar marca, rodar REO, montar moodboard/stylescape, definir color-grade ou avaliar logo. | Vignelli, Gerstner, Lorenz (Núcleo Fixo/Faixa Flexível), REO, Moodboard/Stylescape, Taste Rules, color-grade, Paul Rand, Cover-the-Logo e licenciamento |
| `references/pecas-sociais-carrosseis-e-thumbnails.md` | Ao projetar/revisar IG (`4:5`, `3:4`, `1:1`), Stories/Reels, Meta Ads (`950 x 979 px`), TikTok, LinkedIn PDF, YouTube ou Canva/Figma. | Tabela mestre 2026 de dimensões/safe zones (`94px` no `4:5` / `960 x 1150 px`, Meta Ads `950 x 979 px`, YouTube `1280 x 720` selo duração livre), hierarquia 3s, carrosséis, thumbnails e pacote Canva/Figma |
| `references/critica-e-anti-padroes-visuais.md` | Ao auditar arte pronta, dar nota `0` a `10`, remover clichês visuais de IA ou rodar testes finais. | 5 testes rápidos (Squint, Grayscale, Redução `150/312/360px`, 12 Peças, Pior Pixel), 16 padrões de clichê visual de IA (2026), anti-padrões clássicos e rubrica `0` a `10` |
| `templates/briefing-direcao-de-arte-5-camadas.md` | Em campanhas multi-formato, lançamentos ou séries (Nível 3). | Molde 5 camadas: História, Visual/Look, Execução, Variantes e Padrões |
| `templates/sistema-de-identidade-visual.md` | Ao documentar manual de marca / Brand Guidelines (Nível 3). | Brand Guidelines com tokens multi-meio, tipografia/fallback, clear space, usos incorretos, foto e Teste do Freelancer |
| `templates/checklist-entrega-e-pre-impressao.md` | Antes de exportar arte digital, fazer passagem de bastão Canva/Figma ou fechar PDF gráfico. | Checklist único acionável: Digital (`sRGB`, safe zones), Canva/Figma e Pré-impressão (`CMYK`, `TAC`, `K100`, sangria, curvas, overprint) |
| `scripts/design_check.py` | Sempre que houver HEX, CMYK, escala tipográfica ou proporções sociais. | CLI Python 3 stdlib (`--json`): `contrast "#FG" "#BG"` (WCAG 2.1 e APCA `Lc` 0.0.98G-4g nativo), `cmyk C M Y K`, `scale BASE RAZAO`, `ratio LARGURA ALTURA` |

## 3. Agent Loop por Nível e Bloco Final Obrigatório

**Precedência de marca:** `brand.md > núcleo fixo > taste rules > padrões desta skill`. **Honestidade visual:** declare o que foi validado matematicamente vs. o que exige inspeção visual no editor.

### Nível 1: Execução direta + validador
1. Resolva em 1 passada com medidas reais e linguagem positiva.
2. Rode `python3 scripts/design_check.py` (`contrast`, `cmyk`, `scale` ou `ratio`). Sem Python, calcule `C+M+Y+K` e `W/H` e marque WCAG/APCA como pendente externo.

### Nível 2: Peça única em 3 etapas + loop numérico
1. **Formato e Safe Zone:** trave canal, dimensões (`design_check.py ratio`) e safe zones (`references/pecas-sociais-carrosseis-e-thumbnails.md`) ou sangria (`3/5 mm`).
2. **Hierarquia e Grid:** defina direção (*"como X, não como Y"*), grid, 1 ponto focal (3s), `30%` a `40%` whitespace e alinhamento à esquerda em blocos `> 2` linhas.
3. **Cor, Tipografia e Validação Numérica:** aplique `60-30-10`, 1 a 2 famílias, escala modular e `45 a 75 CPL (corpo/texto corrido)`. Valide em `design_check.py` (`contrast`, `scale` e `cmyk` quando aplicável). Se algum número falhar, corrija só a variável reprovada e revalide até fechar `PASS` (teto de 2 rodadas de ajuste; se ainda falhar no teto, encerre como `TETO_ATINGIDO` / `REVISAR` entregando o melhor estado e listando a variável reprovada).

### Nível 3: 5 etapas reais com gate binário (teto de 3 rodadas)
Execute as 5 etapas abaixo com gate binário (`PASS`/`CORRIGIR`). Em caso de `CORRIGIR`, corrija cirurgicamente somente a etapa reprovada e reexecute a validação até atingir `PASS` em todas as etapas e nota `>= 8.5/10` (teto máximo de **3 rodadas**; se não atingir no limite, encerre como `TETO_ATINGIDO` / `REVISAR`, entregue o melhor estado e aponte explicitamente o item pendente):

1. **Etapa 1 (Formato e Safe Zone):** trave público, canal, dimensões (`design_check.py ratio`), safe zones (`references/pecas-sociais-carrosseis-e-thumbnails.md`) ou sangria (`3/5 mm`). **Gate:** formato e áreas críticas protegidas (`PASS`/`CORRIGIR`).
2. **Etapa 2 (Direção, Hierarquia e Grid):** traduza posicionamento (*"como X, não como Y"*), escolha grid, garanta 1 ponto focal (3s), `30%` a `40%` whitespace e alinhamento à esquerda em blocos `> 2` linhas. **Gate:** leitura 1º/2º/3º clara (`PASS`/`CORRIGIR`).
3. **Etapa 3 (Cor, Tipografia e Validação Numérica):** aplique `60-30-10`, 1 a 2 famílias, escala modular, `45 a 75 CPL (corpo/texto corrido)`, `Leading -> Tracking -> Kerning` e valide em `design_check.py` (`contrast`, `scale`, `cmyk`). **Gate:** WCAG AA, APCA `Lc` e números aprovados (`PASS`/`CORRIGIR`).
4. **Etapa 4 (Prompt IA ou Fechamento Técnico):**
   - **Via A (tipografia exata, carrossel, impresso):** camadas Canva/Figma ou fechamento gráfico (`references/cor-contraste-e-pre-impressao.md` e `templates/checklist-entrega-e-pre-impressao.md`).
   - **Via B (cena/foto/ilustração IA):** prompt positivo com espaço negativo limpo e texto/logo fora da geração (`references/pecas-sociais-carrosseis-e-thumbnails.md`). **Gate:** executável sem ambiguidade (`PASS`/`CORRIGIR`).
5. **Etapa 5 (Reanálise Crítica):** rode os 5 testes rápidos + rubrica de `references/critica-e-anti-padroes-visuais.md` (`>= 8.5/10`). **Gate:** `>= 8.5/10` e zero clichê visual de IA (`PASS`/`CORRIGIR` cirúrgico na etapa falha).

### Bloco final obrigatório (sem travar one-shot)
Entregue sempre a direção e especificação completas em one-shot, sem pausar para pedir briefing antes de agir. Ao final de toda resposta (Níveis 1, 2 e 3), adicione um bloco curto de **Dúvidas e premissas assumidas** (2 a 5 bullets) listando:
- **Premissas assumidas** (formato, suporte digital/impresso, público ou canal não informados).
- **Perguntas de briefing / pontos em aberto** que podem alterar a execução final (ex.: perfil ICC da gráfica, licença de fonte, variação de idioma ou arquivos de marca).

## 4. Fronteiras com outras skills da suíte

- Código HTML/CSS/JS/React, landing pages e UI web: `sites-e-apps`.
- Diagramas vetoriais SVG, fluxogramas e arquiteturas: `diagrama-svg`.
- Roteiros de vídeo curto (Reels, TikTok, Shorts) e decupagem: `roteiro-curto`.
- Vídeos MP4/overlays por código: `video-code`.
- Estratégia editorial, copy, legendas e hooks de Instagram: `insta-conteudo`.
- Fotos hiper-realistas casuais de câmera: `foto-real`.
## Autonomia Investigativa, Teste Próprio e Autocura

- **Diagnóstico proativo:** verifique antes de fechar a peça contraste WCAG/APCA, hierarquia de leitura em 3s, safe zones, proporção `60-30-10` e limites de pré-impressão (`TAC <= 300%`, sangria e fontes em curvas quando impresso).
- **Teste próprio:** rode `scripts/design_check.py` sobre as especificações ou arte gerada e consulte as referências de tipografia, cor ou fechamento antes de declarar `PASS`.
- **Correção cirúrgica:** ajuste somente a camada reprovada (contraste, grid, espaço negativo ou margem) e reexecute o validador em loop até atingir `PASS` (teto de 2 rodadas no Nível 2 e 3 rodadas com rubrica `>= 8.5/10` no Nível 3; no teto, encerre como `TETO_ATINGIDO` / `REVISAR` com pendências explícitas).
