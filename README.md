<div align="center">

# 5D Urbanístico · Orla do Grant · Barra Velha/SC

**Visualizador 5D da Revitalização da Orla do Grant**: maquete 3D georreferenciada, orçamento (5D) e cronograma físico-financeiro (4D).

> Projeto ainda não executado · em trâmite para a etapa de licitação, após a aprovação do gestor.

## [🌐 Abrir o visualizador](https://jhonylira.github.io/5D-urbanistico-Orla-do-grant_Barra_velha/)

![Vista geral do modelo 3D da Orla do Grant](assets/previa_geral.png)

</div>

---

## 📌 Sumário

1. [O projeto](#-o-projeto)
2. [O que é um projeto 5D (explicado para leigos)](#-o-que-é-um-projeto-5d-explicado-para-leigos)
3. [Por que o 5D importa em obras públicas](#-por-que-o-5d-importa-em-obras-públicas)
4. [Como o trabalho foi feito](#-como-o-trabalho-foi-feito)
5. [Galeria](#-galeria)
6. [Como usar o visualizador](#-como-usar-o-visualizador)
7. [Decisões técnicas do projeto](#-decisões-técnicas-do-projeto)
8. [Controle de qualidade: as 16 regras anti-erro](#-controle-de-qualidade-as-16-regras-anti-erro)
9. [Autoria](#-autoria)
10. [Transparência e uso](#-transparência-e-uso)

---

## 🏖️ O projeto

| | |
|---|---|
| Obra | Revitalização da Orla do Grant (AMV-BV-0054) |
| Local | Rua Jair Viana, Itajubá II, Barra Velha/SC |
| Extensão da orla | 477,00 m |
| Área de intervenção | 4.918,36 m² |
| Espaços de contemplação e lazer | 460,65 m² (Praças I, II e III) |
| Pavimento asfáltico (recape + novo) | 3.183,24 m² |
| Calçadas em concreto | 1.093,00 m² |
| Gramado | 621,30 m² |
| Orçamento de referência | R$ 1.448.680,34 (EngeGOV, 04/12/2026 · SINAPI SC 10/2026 · BDI 20,70 % e 15,28 % nos materiais betuminosos) |
| Prazo previsto | 10 meses |
| **Situação** | **Projeto ainda não executado, em trâmite para a etapa de licitação, após a aprovação do gestor.** |

A intervenção requalifica o trecho urbano litorâneo da Orla do Grant: calçadas e rampas acessíveis, ciclovia, faixas elevadas para travessia segura, drenagem, recapeamento, sinalização, iluminação pública, paisagismo, mobiliário urbano, playground, pergolados, deck e cinco pontos de contemplação voltados para o mar.

---

## 🎓 O que é um projeto 5D (explicado para leigos)

Pense em uma maquete que, além de mostrar a obra, **sabe quanto cada parte custa e quando ela será construída**:

| Dimensão | O que significa | Exemplo nesta obra |
|---|---|---|
| **3D** — Geometria | O desenho tridimensional de cada elemento, no lugar exato | A ciclovia, os postes nas coordenadas reais, a rampa acessível até a areia |
| **4D** — Tempo | O cronograma: *em que mês* cada parte é executada | O controle "Mês 1 … Mês 10" mostra a obra crescendo |
| **5D** — Custo | O orçamento ligado a cada objeto 3D | Clicou no pergolado → aparecem o item do orçamento, a quantidade e o custo com BDI |

Ou seja: **3D (o quê) + 4D (quando) + 5D (quanto)**. Quando uma quantidade muda no modelo, o custo e o cronograma mudam junto.

---

## 🏛️ Por que o 5D importa em obras públicas

- **Transparência para a população.** Qualquer pessoa consegue ver o que será construído, onde e quanto custa, sem precisar ler planilhas técnicas ou pranchas de engenharia.
- **Menos erros no orçamento.** Quantidades medidas sobre o projeto georreferenciado e conferidas por regras automáticas evitam os erros mais comuns: unidade trocada (m² no lugar de m³), espessura errada, transporte esquecido ou item contado duas vezes.
- **Melhor decisão do gestor.** Ver o projeto em 3D, mês a mês e com custo por espaço ajuda a definir prioridades, etapas e ajustes antes da licitação, quando mudar ainda é barato.
- **Licitação mais clara.** Orçamento ligado ao projeto, com referências oficiais (SINAPI e SICRO) e BDI conforme o Acórdão TCU 2622/2013, reduz dúvidas das empresas e riscos de aditivos.
- **Fiscalização e controle social.** Durante a obra, o modelo serve de referência para conferir o que foi executado, por etapa e por valor, pela fiscalização, pelos órgãos de controle e pela comunidade.
- **Acessibilidade e segurança.** Rampas, corrimãos, pisos táteis e faixas elevadas podem ser verificados visualmente quanto à NBR 9050 antes de sair do papel.

---

## 🧭 Como o trabalho foi feito

1. **Projeto como fonte.** As pranchas do projeto executivo (DWG) e a topografia foram lidas diretamente, em coordenadas UTM SIRGAS 2000.
2. **Foto aérea real.** O projeto foi sobreposto à ortofoto de drone de 5 cm, conferindo a implantação com o terreno existente.
3. **Modelo 3D.** Cada elemento da obra (pisos, rampa, praças, mobiliário, postes, vegetação) foi modelado no Blender e exportado em glTF.
4. **Orçamento ligado ao modelo.** Os 98 itens do orçamento oficial (EngeGOV) foram vinculados aos elementos 3D e às zonas da obra.
5. **Cronograma 4D.** Cada item recebeu o mês de execução, gerando a curva S de desembolso.
6. **Conferência automática.** O orçamento passou pelas 16 regras anti-erro antes da publicação.
7. **Visualizador web.** Tudo roda no navegador, no computador ou no celular, sem instalar nada.

---

## 🖼️ Galeria

| Vista geral | Praça I | Praça III (rampa + pergolado) |
|---|---|---|
| ![Vista geral](assets/previa_geral.png) | ![Praça I](assets/previa_praca1.png) | ![Praça III](assets/previa_praca3_rampa_pergolado.png) |

**Projeto (DWG) sobre a foto aérea real**: as linhas do projeto desenhadas sobre a ortofoto de 5 cm.

| Implantação geral | Área de Lazer I | Área de Lazer II | Contemplação + Rampa |
|---|---|---|---|
| ![implantação](assets/overlay_implantacao_x_ortofoto.png) | ![lazer 1](assets/overlay_lazer1.png) | ![lazer 2](assets/overlay_lazer2.png) | ![rampa](assets/overlay_contemplacao_rampa.png) |

---

## 🕹️ Como usar o visualizador

Ao abrir pela primeira vez, um **tour guiado** mostra cada recurso. Ele pode ser repetido a qualquer momento pelo botão **🎓 Tour**.

| Ação | Como fazer |
|---|---|
| 🔄 **Girar** | Arraste com o botão esquerdo do mouse (ou 1 dedo no celular) |
| 🔍 **Zoom** | Roda do mouse (ou pinça com 2 dedos); a câmera nunca perde a obra de vista |
| ✋ **Mover** | Botão direito do mouse (ou 2 dedos arrastando) |
| 👆 **Clicar e entender** | Clique em qualquer elemento: abre o cartão com explicação, item do orçamento e custo com BDI |
| 🎥 **Câmeras guiadas** | Vista Geral · Áreas de Lazer I e II · Contemplação · Rampa e 3º Pergolado · Faixas Elevadas · Planta Aérea |
| 🗺️ **Mapa 2D e Ortofoto** | O mapa no canto mostra onde você está; clique para ir a qualquer trecho. O botão Ortofoto liga a foto aérea real |
| 📅 **Simulação 4D** | ▶ Play (ou barra de espaço) mostra a obra mês a mês, com a curva S |
| 📐 **Detalhamento** | Clique num mobiliário (banco, lixeira, pergolado, floreira, deck, chuveiro, guarda-corpo, poste): abre a vista explodida 3D e as pranchas de detalhe |
| 🐺 **Modo Lobo** | Passeio em 3ª pessoa: **W A S D** anda, **Shift** corre, **Espaço** pula, **E** abre o detalhamento próximo, **Esc** sai |
| 🌙 **Modo Noite** | Tecla **N**: os 17 postes de iluminação acesos |
| 🌦 **Ambiente** | Sol pela hora e data reais de Barra Velha, vento, chuva e maré (simulação visual, não é estudo de inundação) |
| 👁 **Camadas** | Liga e desliga cada elemento: obra, sinalização, edificações do entorno, vegetação, mar, terreno |
| 🎯 **Duplo clique** | Define o novo ponto de foco da câmera |

---

## ✅ Decisões técnicas do projeto

| # | Decisão | Valor adotado |
|---|---|---|
| **D1** | Espessura da calçada de concreto | **10 cm** |
| **D2** | Camada de concreto asfáltico das 5 faixas elevadas | **5 cm** |
| **D3** | Distância média de transporte (jazida e bota-fora) | **50,79 km**, conforme orientação da engenharia da Prefeitura |
| **D4** | Sinalização horizontal | **Mista**: tinta acrílica + termoplástico extrudado 3,0 mm |
| **D5** | Mobiliário | 9 balizadores de concreto e 5 lixeiras de 92 L |
| **D6** | Prazo de execução | **10 meses** |
| **D7** | BDI e data-base | **20,70 %** (obra) e **15,28 %** (materiais betuminosos, TCU 2622/2013) · SINAPI SC 10/2026 · SICRO SC 07/2026 |
| **D8** | Endereço oficial | **Rua Jair Viana, Itajubá II (Orla do Grant), Barra Velha/SC** |

---

## 🛡️ Controle de qualidade: as 16 regras anti-erro

Antes de publicar, o orçamento é conferido por regras automáticas que barram os erros mais comuns em obras públicas:

| Regra | O que verifica |
|---|---|
| R-01 | Conservação dimensional (área × espessura = volume) |
| R-02 | Transporte obrigatório de todo material movimentado (m³ × km) |
| R-03 | Limite técnico de distância da composição de transporte |
| R-04 | Quantidade não multiplicada duas vezes |
| R-05 | Espessura da composição igual à do memorial |
| R-06 | Somas só entre grandezas da mesma unidade |
| R-07 | Nenhum item zerado, sem código ou sem composição aberta |
| R-08 | BDI diferenciado conforme o Acórdão TCU 2622/2013 |
| R-09 | Data-base única e preço único por insumo |
| R-10 | Camadas sobrepostas (base, sub-base, revestimento) coerentes entre si |
| R-11 | Ambiente marinho (concreto CAA IV) e acessibilidade (NBR 9050) |
| R-12 | Quadro de quantidades do projeto igual ao orçamento, item a item |
| R-13 | Constantes normativas (ABNT e DNIT) travadas |
| R-14 | Balanço de massas de demolição e entulho |
| R-15 | Escopo obrigatório completo, cronograma e responsabilidade técnica |
| R-16 | Revisão de texto e higiene dos documentos |

---

## 👤 Autoria

Projeto elaborado por **Jhony Lira**, em exercício como Arquiteto e Urbanista da **AMVALI — Associação dos Municípios do Vale do Itapocu**, Especialista em Cidades Responsivas, para a **Prefeitura Municipal de Barra Velha/SC**.

Modelo do personagem do Modo Lobo: "Wolf low-poly rigged" © 3DHaupt (BlendSwap #24800). As edificações do entorno são volumes ilustrativos (gabaritos), sem levantamento cadastral.

---

## ⚖️ Transparência e uso

Este visualizador é publicado em atenção ao princípio da publicidade (art. 37 da Constituição Federal) e à Lei de Acesso à Informação (Lei nº 12.527/2011), para **interação e consulta pública**.

**Permissão apenas para interação e consulta pública.** Não é autorizada a cópia, modificação, redistribuição ou uso comercial do conteúdo sem autorização do autor (ver [LICENCA.md](LICENCA.md)).

> [!NOTE]
> Os valores são de referência técnica e não substituem os documentos oficiais do processo (pranchas, memorial descritivo e planilha orçamentária protocolados na Prefeitura). Imagens de mobiliário e playground são ilustrativas.
