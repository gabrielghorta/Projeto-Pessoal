# Decisões pendentes — documento único

CT 10.239/2026 · consolidado em 17/10/2026. Substitui as listas espalhadas pelos documentos das etapas; essas listas passam a apontar para cá.

Cada decisão traz as opções, o impacto, a recomendação e **o que fica bloqueado enquanto ela não sai**. A regra provisória vale até a sua decisão. O sistema nunca preenche aprovação, responsável autorizado nem condição da Caesb por conta própria.

| Situação | Significado |
|---|---|
| **ABERTA** | aguardando você |
| **PROVISÓRIA** | regra provisória em uso, documentada |
| **DECIDIDA** | registrada, com data |

## 1. Dados, controles e projeto

| ID | Decisão | Opções | Impacto | Recomendação | Regra provisória / o que fica bloqueado |
|---|---|---|---|---|---|
| D-01 | Aprovar o conjunto de controles CTRL-01 (valores esperados das planilhas REV01/REV08/BM REV04/REAJUSTE REV03) | aprovar, preenchendo você mesmo `aprovacao` em `config/controles.json` / corrigir valores | Sem isso, a importação no banco real é recusada (`CONTROLE_SEM_APROVACAO`). A simulação funciona. | Conferir cada valor na fonte e aprovar. | **Bloqueia** a importação real. Testes e demonstrações usam o perfil TESTE. **Decidida: D-231 (§41).** |
| D-02 | Confirmar os vínculos explícitos da DEC-0001 (`config/decisoes.json`) | confirmar / ajustar | Define quais avisos da 06.2 ficam ligados à decisão. | Conferir os elementos citados. | Os vínculos atuais seguem como estão; nenhum novo é criado automaticamente. |
| D-03 | Posição de MV-11, VTF-12 e VTF-16 | informar a coordenada com fonte / manter sem posição | Ficam fora do mapa, na bandeja "sem posição". | Obter da topografia. | Sem coordenada inventada. |

## 2. Acesso e responsáveis

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-10 | Distribuição dos perfis (quem é administração, engenharia, almoxarifado, equipe, topografia, cadastro) e o que cada perfil pode fazer | aprovar a matriz de `config/perfis.json` / ajustar | Define quem lança, verifica, confere e corrige. | Revisar a matriz proposta; criar os usuários reais você mesmo (`python usuarios.py criar`). | **PROVISÓRIA**: matriz proposta em uso nos testes. Nenhum usuário real é criado pelo sistema. **Decidida: D-232 (§41).** |
| D-11 | Quem pode verificar intervalos e soldas, e se precisa ser de perfil diferente de quem informou | mesmo perfil, pessoa diferente (hoje) / perfil específico (engenharia/fiscalização interna) | Segregação de funções. | Verificação só por engenharia, pessoa diferente. | **PROVISÓRIA**: pessoa diferente (usuário da sessão) e permissão `verificar`. **Decidida: D-232 (§41).** |

## 3. Campo e cadastro

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-12 | Reaterro sem cadastro de campo até a data | alerta (hoje) / bloqueio | Bloquear evita fechar vala sem levantamento, mas trava a equipe se o topógrafo atrasar. | Bloquear, com exceção registrada pela engenharia. | **PROVISÓRIA**: alerta. |
| D-13 | Herança da foto de sinalização pelo nó (D3) | qualquer data (hoje) / mesma data / janela de N dias | Evidência de sinalização no dia do serviço. | Mesma data ou janela de 1 dia. | **PROVISÓRIA**: sem conferência de data. |
| D-14 | Conferência interna obrigatória antes do protocolo no GDOC | opcional (hoje; só NÃO CONFORME bloqueia) / obrigatória | Reduz negativas no GDOC. | Obrigatória. | **PROVISÓRIA**: a falta é pendência. |
| D-15 | Levantamento de campo completo antes de enviar à empresa de cadastro | alerta (hoje) / bloqueio | — | Bloqueio. | **PROVISÓRIA**: alerta. |
| D-16 | Retificação depois do OK interno | recusada (hoje) / permitida com estorno da proposta de medição de TESTE e volta da esteira | O OK já gerou proposta e entrada na esteira. | Permitir só antes do fechamento da medição, com estorno da proposta. | **BLOQUEADA** depois do OK. **Decidida: D-235 (§41).** |
| D-17 | Roteiro da conferência interna do cadastro (6 itens) | aprovar / ajustar | — | Ajustar aos critérios da Ankara. | **PROVISÓRIA**: 6 itens propostos. |
| D-18 | Verificação dos intervalos e soldas exigida antes do OK interno | não (hoje) / sim | — | Sim. | **PROVISÓRIA**: não exigida. |
| D-20 | Liberação topográfica antes do assentamento | alerta / bloqueio | Evita vala fora da locação. | Alerta no início; bloqueio depois do treinamento. | **DECIDIDA pelo responsável em 23/10/2026: bloqueio.** A ordem topografia → serviço → cadastro é obrigatória (seção 10, D-115). |
| D-22 | Não conformidade aberta impede o OK interno do trecho/nó? | não (hoje) / sim | Evita validar internamente o que tem correção pendente. | Sim. | **PROVISÓRIA**: só alerta nas pendências. |
| D-21 | Etapas executivas obrigatórias e sua ordem (locação, escavação, assentamento, cadastro, reaterro, recomposição, teste de estanqueidade) | quais e em que ordem | Pré-requisitos de campo. | Locação → assentamento → cadastro → reaterro obrigatórios; escavação informativa. | **PROVISÓRIA**: só assentamento como pré-requisito de cadastro e reaterro. |

## 4. Compras e almoxarifado

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-40 | Quem aprova a solicitação de compra e emite o pedido | engenharia / administração / alçada por valor | Controle de gastos. | Engenharia aprova; administração emite. | **PROVISÓRIA**: permissões `compras_aprovar` (engenharia, pessoa diferente de quem solicitou) e `compras_pedir` (administração). |
| D-41 | Quem faz a inspeção de recebimento (aceite/recusa) e quais documentos exige | almoxarifado / engenharia / laudo do fabricante | Material entra em estoque só depois do aceite. | Almoxarifado com laudo; engenharia em material hidráulico. | **PROVISÓRIA**: almoxarifado, com referência do laudo obrigatória. |
| D-42 | Quem aprova ajuste de inventário | almoxarifado / engenharia | — | Engenharia. | **PROVISÓRIA**: permissão `inventario_ajustar` (engenharia). |
| D-44 | Compra de emergência sem solicitação aprovada | proibida (hoje) / permitida com aprovação posterior | Hoje todo pedido nasce de solicitação aprovada por outra pessoa. | Manter; emergência com aprovação no mesmo dia. | **PROVISÓRIA**: proibida. |
| D-43 | Reserva vencida (data passada) | liberar manualmente (hoje) / expirar automaticamente após N dias | Saldo preso. | Aviso + liberação manual em lote. | **PROVISÓRIA**: manual. |

## 5. Medição e faturamento (matriz de regimes)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-30 | A fiscalização aceita medir rede por intervalo dentro do mês, ou só trecho completo? | intervalo / trecho completo (hoje) | Define a apuração mensal. | Perguntar à fiscalização da Caesb. | **PROVISÓRIA**: só trecho completo (OK interno). Apuração por intervalo só como conferência. **Decidida: D-236 (§41).** |
| D-31 | Item de BM e regra de quantidade das soldas | — | — | Precisa de fonte. | **BLOQUEADA**: SOLDA fica PENDENTE. **Decidida: D-230 (§40).** |
| D-50 | Item de BM dos 14 serviços sem item comprovado (lastro, areia, reaterro, carga, escoramento, transporte, sondagem, tapume, sinalização, passadiços, recomposição) | — | — | Precisa de fonte ou composição da Caesb. | **BLOQUEADA**: PENDENTE, fora do valor. **Decidida: D-249 e D-250 (§41).** |
| D-51 | Divisão da escavação mecanizada entre 5.4.11/5.4.13 e 5.4.15/5.4.14 | critério de campo / medição por item | — | — | Simulação marcada como estimativa; **bloqueia** a medição oficial. **Decidida: D-237 (§41).** |
| D-52 | Itens 5.16.x para os 4 trechos MND localizados | — | — | — | **BLOQUEADA**: assentamento MND PENDENTE; sem substituição por vala. **Decidida: D-238 (§41).** |
| D-53 | Itens do BM em cada categoria do SL0327 (§7.1, §7.2, §7.3) | — | — | Gerar lista candidata para você marcar. | **BLOQUEADA**: material PENDENTE. **Decidida: D-239 (§41).** |
| D-54 | Regime das conexões PEAD e regime normal de material (cláusula 2.16 do Edital) | — | — | Ler a 2.16 e o TR. | **BLOQUEADA**. **Decidida: D-239 (§41).** |
| D-55 | Revisão que vale para a parcela elegível do reajuste (REV03 × REV04) e pedido de reajuste protocolado | — | — | — | Simulação marcada como hipótese; **bloqueia** a oficial. **Decidida: D-233 (§41).** |
| D-56 | Liberação da medição oficial e do modelo `01ª MC` | — | Só depois de D-30…D-55 e da validação do acesso. | — | **BLOQUEADA** (`medicao_oficial_liberada = NAO`). Depois das decisões de 18/11 (§41), falta implementar D-235 a D-237, D-239, D-240, D-242, D-244 e D-245 e receber a resposta do ofício (D-248). |
| D-57 | Teto por subgrupo: regra contratual ou controle interno? | — | Hoje desconta o excedente na simulação. | — | Hipótese listada. **Decidida: D-248 (§41).** |
| D-58 | Critério da medição do cadastro (2.2_5.2.1) e se o memorando ESET é exigido | — | — | — | **PROVISÓRIA**: mede na etapa 6 da esteira, na medição de TESTE. **Decidida: D-241 (§41).** |
| D-59 | Conferência interna da medição pela engenharia antes do fechamento: obrigatória? roteiro? pessoa diferente de quem deu o OK interno? | obrigatória com roteiro de 5 itens (hoje) / opcional / obrigatória e por outra pessoa | Evita fechar com duplicidade ou evidência perdida; a conferência deixa de valer se um lançamento mudar. | Obrigatória; roteiro ajustado pela Ankara; outra pessoa quando houver dois engenheiros. | **PROVISÓRIA**: obrigatória (CONFORME e vigente), roteiro de 5 itens, sem exigir outra pessoa. A CONFORME é recusada com duplicidade ou foto obrigatória ausente. **Decidida: D-234 (§41).** |

## 6. Implantação

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-60 | Acesso de campo: rede local do canteiro, servidor privado hospedado (com HTTPS) ou só o computador do escritório | hospedagem paga / grátis com limite / computador do escritório com link | Com login pronto, é a hospedagem que permite o celular. | — | **DECIDIDA em 17/10/2026 pelo responsável:** link pela internet a partir do computador do escritório (túnel gratuito da Cloudflare, https://….trycloudflare.com), com usuário e senha por pessoa. O link só liga depois do administrador real; os usuários de demonstração são desativados; a configuração só é feita no próprio computador. Limites: o link vale enquanto o programa estiver aberto e muda a cada reinício. Planilhas e mapa passam a ser versionados no GitHub (públicos, por decisão do responsável). **REVISTA em 18/10/2026 pelo responsável:** o sistema tem de rodar na nuvem, sem depender de computador ("empresa pequena, sem servidor"), com link fixo e acesso muito fácil. Preparado: `nuvem.py` (mesmo servidor, modo nuvem atrás do https da hospedagem) com receitas para PythonAnywhere (grátis, 512 MB, um clique por mês) e Render (cerca de US$ 7,25/mês, disco persistente), em `docs/NUVEM.md`. **Pendente do responsável:** escolher a hospedagem e criar a conta no nome dele (D-62). |
| D-62 | Hospedagem da nuvem | PythonAnywhere grátis / Render pago / outra | Conta, cartão e custo são do responsável; espaço para fotos decide o tempo de vida do plano grátis. | Começar no PythonAnywhere; passar ao Render quando as fotos encherem os 512 MB. | **PENDENTE:** criar a conta e seguir `docs/NUVEM.md`. |
| D-61 | Funcionamento sem internet (necessidade e alcance) | não precisa / leitura offline / lançamento offline com sincronização | Lançamento offline exige resolver conflitos. | Confirmar a necessidade antes de implementar. | **NÃO INICIADO** por regra. |
| D-63 | Onde ficam os documentos oficiais da obra | arquivos no servidor / links do Google Drive | O servidor grátis tem 512 MB; o Drive da obra tem 1 TB. | Links do Drive, sem chave de API do Google. | **DECIDIDA em 18/10/2026 pelo responsável:** os arquivos e as fotos ficam no Google Drive da obra; o site guarda só o endereço de cada um. Feito: aba 8. Documentos (esquema v14, `documentos_obra`), com a lista vinda da planilha-índice (link ou CSV, com prévia) ou do cadastro na tela, só links do Google, nada apagado. Guia em `docs/DOCUMENTOS.md`. Em 19/10/2026: a pasta foi organizada (índice de 6.690 linhas) e o site passou a falar direto com o Drive pela conta do responsável (esquema v15, `drive.py`, guia em `docs/GOOGLE_DRIVE.md`): fotos de campo e anexos das notas sobem sozinhos, com a pasta mostrada no app; o original continua no servidor. **Pendente do responsável:** criar o acesso no Google Cloud, conectar, compartilhar a pasta com a equipe e importar o índice. |
| D-64 | Telas por perfil | só gravação por perfil / também a leitura por tela | O encarregado não precisa ver compras, estoque e valores. | Leitura por tela, conferida no servidor. | **DECIDIDA em 19/10/2026 pelo responsável:** encarregado (e supervisor de campo) vê Mapa iluminado e Campo; almoxarife, também o Almoxarifado; Engenharia e Administração, tudo, inclusive criar e excluir contas. A tela Documentos sai do menu: documentos abrem direto no Drive. |
| D-65 | Fotos no servidor grátis (512 MB) | original no servidor / original só no Drive com miniatura | ~8.000 fotos de 1 a 3 MB não cabem no servidor grátis. | Original só no Drive depois de conferido pelo MD5 do Google; miniatura e SHA-256 no servidor. | **DECIDIDA em 19/10/2026 pelo responsável:** Drive numa conta Google só da obra; notas e laudos continuam também no servidor. |
| D-66 | Quem registra a liberação topográfica e o cadastro de campo | o encarregado no lançamento do dia / a engenharia em abas próprias | As duas equipes são terceirizadas e não entram no sistema. | Abas próprias, só Engenharia e Administração registram. | **DECIDIDA em 19/10/2026 pelo responsável:** abas Topografia e Cadastro de campo no grupo Execução; o lançamento do dia não aceita mais cadastro de campo (403 para quem não tem `cadastro_campo`); os perfis TOPOGRAFIA e CADASTRO ficam só de consulta. O levantamento avulso (sem apontamento nem equipe) tem retificação própria (esquema v17) e é aceito também depois do OK interno, porque não muda metros nem quantidades. Próximo passo: o registro passa a vir do PDF da Nota de Serviço (plano no quadro de telas). |
| D-67 | Menu principal | 6 opções (com LEV e Medição soltos) / 4 opções | Menu mais curto; LEV e Medição são do escritório. | 4 opções. | **DECIDIDA em 19 e 21/10/2026 pelo responsável:** Mapa iluminado, Execução, Almoxarifado e Administrativo; LEV e Medição dentro do Administrativo. O grupo "Campo" passa a se chamar **Execução** (o mesmo nome da pasta 03_EXECUCAO_DE_CAMPO do Drive). Em 21/10/2026 o Almoxarifado virou **Planejamento** (D-75). |
| D-68 | Trecho físico (conexão a conexão) | linha da 06.1 / cadeia de linhas entre conexões reais | A Nota de Serviço vai de conexão a conexão; a 06.1 corta o tubo em cruzamentos (semicírculo), divisas de zona e limites de MND. | Cadeia de linhas, com a 06.1 intacta para o BM e a medição. | **DECIDIDA em 20/10/2026 pelo responsável** (PR #2, `topologia.py`, `config/topologia.json`, `docs/TOPOLOGIA_TRECHOS.md`): todo trecho termina numa conexão; cruzamento com semicírculo, divisa de zona e limite de MND juntam; tubo ao lado de nó sem semicírculo junta e fica a conferir pela engenharia; conexão no meio de uma linha da 06.1 (ventosa, hidrante, tê) é fim de trecho físico; os pontos em que a 06.2 não fecha não juntam até a projetista revisar. |
| D-75 | Grupo do menu do almoxarifado | Almoxarifado (estoque, check-in, compras) / Planejamento (o planejamento da obra com o almoxarifado dentro) | O planejamento e a saída de material são o mesmo trabalho: programar a equipe e liberar o material do trecho. | Planejamento. | **DECIDIDA em 21/10/2026 pelo responsável:** o grupo Almoxarifado vira **Planejamento** (id `planejamento`): Dados da obra, Programação das equipes, Cronograma da obra, Estoque e movimentos (com o aceite ou a recusa do material entregue), Compras e notas, Check-in e check-out. A Programação e o Dados da obra saem do Administrativo. O almoxarife passa a abrir o Dados da obra: libera o material e recebe a devolução, mas não programa (`planejar` continua só da Engenharia e da Administração). |
| D-76 | Dados da obra | mapa técnico REV02 embutido / mapa de planejamento próprio sobre o traçado do REV02 | O REV02 é o desenho do projeto; planejar pede escolher trechos, ver equipes e material e gravar. | Mapa próprio; o REV02 continua abrindo à parte. | **DECIDIDA em 21/10/2026 pelo responsável:** Ctrl+clique (ou "Juntar trechos" no celular) junta trechos; cada linha traz o trecho físico inteiro; **o nó entre dois trechos escolhidos entra sozinho** (dois cliques, não três). Programar por período cria uma programação por alvo e por dia de trabalho (um lote, cancelável); liberar o material abre o check-in da equipe (ou soma ao check-in do dia) e marca como realizadas as programações do dia para a seleção; dia futuro vira reserva; a devolução é o check-out. A sugestão de material vem do projeto (tubo pelo que falta assentar; peças da 06.2 dos nós pelo BM Vertical, com o subgrupo HIDROMECÂNICO quando o item aparece em mais de um) e fica limitada ao que há no almoxarifado. A equipe com check-in no dia acende os trechos dela como "em execução" no Mapa iluminado. Sem mudança no esquema do banco (`dados_obra.py`, `web/planejamento.js`). |
| D-77 | Cronograma da obra (MS Project) | ler o .mpp / ler o que o Project exporta | O .mpp é um formato fechado do Project. | XML do Project; também .xlsx e .csv exportados. | **DECIDIDA em 21/10/2026 pelo responsável** (envio do cronograma inteiro no Planejamento): o arquivo fica guardado como veio em `documentos/cronograma/` (o backup copia), com o histórico das versões; as tarefas se ligam à frente e aos trechos citados no nome ("TR001 a TR010", com zona e PB herdadas das tarefas-resumo), e a tela mostra o % do Project ao lado do assentado registrado no sistema. **Pendente:** a convenção de nomes das tarefas no Project (zona, PB e trechos) para a ligação ficar completa. |
| D-78 | Satélite nos mapas | sem fundo / as fotos das 25 PBs como estão no mosaico / as fotos alinhadas e cortadas nas zonas | O mosaico deixava a PB20 de fora (ela é girada no REV02) e a folha inteira de cada PB cobria a vizinha (emendas tortas). | Matriz completa de cada PB, cada uma recortada pelo seu quadro, e o conjunto cortado no limite das zonas. | **DECIDIDA em 21/10/2026 pelo responsável:** o satélite fica no Mapa iluminado e no Dados da obra, alinhado e cortado no limite das zonas (fora delas não aparece nada). Aproximando, as PBs à vista entram em resolução cheia. Cerca de 3 % da área das zonas, na borda, não tem foto em nenhuma PB do REV02 e fica escura. A divisão das PBs (quadro e nome) aparece só no Dados da obra, como camada. No menu lateral, o traço fica entre Início e Mapa iluminado. **Revista em 22/10/2026 pelo responsável:** o Dados da obra fica sem plantas baixas (nem as fotos nem a divisão das PBs), só zonas, nomes, trechos, nós e pinos; o satélite fica só no Mapa iluminado. No mesmo dia, os dois mapas ficaram leves: tracejado em pedaços, véu no lugar do filtro CSS e um desenho por quadro no zoom (medições em `tests/test_telas.py`, `test_mapas_sem_o_que_travava_de_perto`). |

## 7. Nota de serviço por upload e diário de obra pela NS do dia (21/10/2026)

Guia: `docs/NOTAS_DE_SERVICO.md`. Esquema v18.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-69 | Topografia, cadastro e serviço de obra pela nota de serviço | digitar o intervalo / enviar a NS em PDF (formato Caesb) | O registro passa a vir do documento da Caesb, sem redigitação; a 06.1 continua a unidade do BM. | NS em PDF, conferida antes de gravar. | **DECIDIDA em 21/10/2026 pelo responsável:** tela Notas de serviço (Execução), só Engenharia e Administração enviam (`notas_servico` + `topografia` ou `cadastro_campo`); ler não grava; registrar grava numa transação, por linha da 06.1, com a referência "NS 012 fl. 01/01". Cadastro só sobre o assentado até a data (o resto fica pendente e "Aplicar o que falta" completa). Serviço guarda PDF e croqui. |
| D-70 | Chave da NS | (contrato, tipo, número) / (contrato, número) / com a data | Se a numeração for única no contrato, nada se perde; se cada tipo numerar à parte, a chave por tipo evita choque. | (contrato, tipo, número); NS do dia também por equipe e dia. | **PROVISÓRIA**: (contrato, tipo, número). Mesmo conteúdo em outro arquivo troca só o arquivo; outro conteúdo com o mesmo número exige anular a anterior. **Pergunta:** a numeração da NS é única no contrato ou por tipo (topografia, cadastro, serviço)? |
| D-71 | Sem nota de serviço | proibir / exceção com motivo | Obra parada por falta de papel × lançamento sem lastro. | Exceção, com motivo. | **DECIDIDA em 21/10/2026 pelo responsável:** os formulários digitados ficam recolhidos em "Sem nota de serviço (exceção)"; trecho lançado à mão só pela Engenharia e pela Administração (`lancar_sem_ns`), com o motivo guardado no apontamento. |
| D-72 | Tolerância entre a NS e o projeto | — | As linhas da 06.1 incluem tubo desenhado no próprio nó (888,89 m em 410 linhas). | Até max(0,10 m; 0,5 %) automático; até 5 % confirmar; acima, erro. | **PROVISÓRIA**: as três faixas do pedido; ajustar depois das primeiras NS reais. |
| D-73 | Mesmo par de nós em PBs diferentes | escolher pela extensão / sempre confirmar | Os números dos nós se repetem entre zonas e PBs (NÓ1.1 em 23 combinações). | Sempre confirmar, com a dica de qual PB a extensão indica. | **PROVISÓRIA**: sempre confirmar; paralelos da mesma PB são separados pelo DE ou pela extensão. |
| D-74 | Croqui | ler o desenho / guardar e mostrar | O texto do AutoCAD sai embaralhado; a foto pode vir torta. | Guardar e mostrar. | **DECIDIDA em 21/10/2026 pelo responsável:** guardado (servidor e Drive) e mostrado; não é lido. **Complemento PROVISÓRIO de 22/10/2026:** do croqui em PDF com texto, só o número da NS, o contrato e a data são conferidos com a nota; o que não bate vira aviso ("confira o croqui"), guardado com a nota e mostrado no Diário de obra. Não bloqueia nem grava nada; o desenho continua sem ser lido. No croqui real da NS 006 esses campos saem limpos. **Pergunta:** manter só como aviso ou recusar o croqui de outra nota? |
| D-80 | Diário de obra pela NS do dia | o encarregado digita / envia a NS executada e o croqui | Ninguém digita o que fez; o sistema lança o inequívoco e a engenharia confere o resto. | NS do dia + croqui. | **DECIDIDA em 21/10/2026 pelo responsável:** tipo EXECUCAO, com equipe e dia; o encarregado envia só para a própria equipe; supervisor, engenharia e administração em nome de uma equipe (permissão `campo`, que o almoxarife também tem hoje). Inequívoco lançado como informado por quem enviou; o resto vai para a fila "NS do dia a conferir". |
| D-81 | Clima no envio da NS do dia | único toque obrigatório da tela / opcional (diário mostra "clima não informado") | O apontamento exige o clima nos dois turnos; a NS não traz o clima. | Único toque obrigatório. | **PROVISÓRIA**: obrigatório no envio (ou já registrado para a equipe e o dia). **Pergunta (a)** ao responsável. |
| D-82 | Como a NS do dia diz a etapa | palavras no título e nas observações / coluna ou bloco próprio na NS / uma NS por etapa | Sem a etapa, o sistema considera assentamento. | Uma palavra no título do grupo (ASSENTAMENTO, REATERRO, ESCAVAÇÃO) ou nas observações. | **PROVISÓRIA**: ASSENT… → assentado; REATERR… → reaterrado (só sobre o assentado); ESCAV… ou VALA ABERTA → escavado; nada escrito = assentado, com aviso; no MND, escavação e reaterro são pulados com aviso. **Pergunta (b)** ao responsável. |
| D-83 | Quem anula o envio da NS do dia | só a engenharia / também o encarregado | O encarregado corrige o próprio erro na hora; depois de verificado, o registro já foi conferido por outra pessoa. | O encarregado até a primeira verificação; depois, só Engenharia e Administração (`retificar_campo`). | **PROVISÓRIA**: como a recomendação. **Pergunta (c)** ao responsável. |
| D-84 | Parada no meio do trecho: de onde vem o sentido | só a engenharia / programação do dia e NS de serviço | Sem o próximo elemento, a NS não diz para que lado a equipe seguiu. | Trecho em que a NS vinha → outro elemento citado → programação do dia da equipe → NS de serviço da zona → engenharia. | **PROVISÓRIA**: nessa ordem. A linha de parada só com estaca e distâncias não é lida com segurança do PDF (nota recusada); com as cotas, é lida. |
| D-85 | Nós e caixas (tê, registro, VRP) na NS do dia | lançar o nó junto com o trecho / NS própria / à mão | A NS do dia diz por onde o tubo passou, não que a peça foi instalada. | Definir com a primeira NS do dia real. | **ABERTA**: hoje o nó e a caixa só entram pelo lançamento à mão (exceção). |

## 8. Apropriação direta, itens a aprovar na base de custo e "medível com restrição" (22/10/2026)

Guias: `docs/MODULO_B_CAMPO.md` (aba Apropriação direta) e `docs/MODULO_E_MEDICAO.md` (gaveta 5 e restrições). Esquema v19.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-90 | Lançamento sem nota de serviço | só a NS / NS + apropriação direta no item do orçamento | O canteiro feito por equipe de outra obra e os gastos do canteiro não vêm por NS e também entram na medição. | Duas abas no Lançamento do dia. | **DECIDIDA em 21 e 22/10/2026 pelo responsável:** aba Apropriação direta, só Engenharia e Administração (`apropriacao`); item como no BM Vertical ou pela busca única; data não futura; pelo menos uma evidência; quem executou (equipe da obra, de outra obra da Ankara, terceiro); estorno com motivo. |
| D-91 | Situação do item na base de custo | várias situações / só aprovado e a aprovar | Item com código provisório ou fora do BM não pode ser medido. | Duas situações; a origem do código como informação. | **DECIDIDA pelo responsável:** aprovado = base Caesb, SINAPI, SICRO (contratuais, do P0) ou código oficial registrado; a aprovar = os 16 XX e os itens novos (**mudou em 04/11/2026, D-205:** os XX estão na base Caesb 01/2025; a aprovar = código vazio ou fora do formato e os itens novos). Vale para toda a medição: o lançamento das gavetas 1 a 4 num item a aprovar fica PENDENTE (`ITEM_A_APROVAR`) e entra sozinho quando o código é registrado. A planilha do BM não muda (`codigos_oficiais`). |
| D-92 | Quantidade do item novo aprovado | entra inteiro / exige a quantidade aprovada no ofício | O item novo não tem quantidade no BM; sem ela, não há "acima da contratada". | Pedir a quantidade aprovada no ofício e tratá-la como a contratada. | **PROVISÓRIA:** aprovado com código e preço, entra inteiro na gaveta 5 (sem a restrição b). **Pergunta ao responsável.** |
| D-93 | Quantidade acima do contrato nas gavetas 1 a 4 | continua proposta com alerta / vai para a lista com restrição | Hoje o acumulado acima do contrato fica no valor, com alerta, e o teto do subgrupo desconta a simulação. | Manter como está até a decisão; a lista "b" já mostra o excedente das apropriações. | **PROVISÓRIA:** só o excedente da apropriação vai para a lista "acima da contratada no BM"; as gavetas 1 a 4 não mudaram. |
| D-94 | Material na lista com restrição | sem valor / com o preço do item do BM | O material do OK interno de nós ficava PENDENTE sem item; o valor parado não aparecia. | Guardar o item no lançamento PENDENTE de material. | **PROVISÓRIA:** o lançamento de material passa a guardar o item (continua PENDENTE, `MATERIAL_SEM_REGIME`); o material recebido e aplicado do almoxarifado, sem item do BM, segue só na elegibilidade. Os itens de material do canteiro (ex.: locação de contêiner, fossa) também ficam parados até a matriz de regimes. |
| D-95 | Quando a restrição cai | o engenheiro relança / entra sozinho | Sem relançar, nada se perde e nada duplica. | Entra sozinho. | **DECIDIDA pelo responsável;** implementação: na medição aberta, o PENDENTE vira PROPOSTO ali mesmo; na fechada, uma cópia entra na próxima medição de teste aberta, apontando para o original (`origem_id`), fora do relatório de duplicidades. Abrir uma medição de teste também propõe o que estava livre. |
| D-96 | Estorno de apropriação já proposta | recusar sempre / desfazer na medição aberta | Corrigir antes de fechar é normal; depois de fechada, a medição está congelada. | Desfazer na aberta; recusar na fechada (D-16). | **PROVISÓRIA:** como a recomendação; a proposta volta a PENDENTE ("apropriação estornada") e nada é apagado. |
| D-97 | Pastas do Drive | — | Os anexos precisam de lugar fixo. | `03_EXECUCAO_DE_CAMPO/03_Apropriacao_Direta/<AAAA-MM>` (evidências) e `05_MEDICAO/01_Base_de_Custo` (ofícios e memorandos da Caesb). | **PROVISÓRIA:** a pasta `05_MEDICAO` é nova no Drive da obra. |


## 9. Mapas fluidos: o gesto pela placa de vídeo (23/10/2026)

Guia: comentários do visor em `web/iluminado.js` (`gestoVista`, `moverVista`, `irPara`, cópia leve, `trechoPerto`). Medição: `ferramentas/desempenho/medir_mapa.js` (condições A, computador do responsável, e B, celular) e `ferramentas/desempenho/conferir_mapa.js` (mapa parado igual ao de antes e clique certo). Só tela: servidor e banco não mudam.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-98 | Como o mapa se move durante o gesto | refazer o SVG a cada quadro (viewBox) / mover e ampliar a imagem pronta (transform) e refazer quando o gesto para | Refazer a cada quadro fazia o navegador recalcular, pintar e rasterizar o SVG inteiro: no zoom com touchpad, 4 a 8 quadros acima de 50 ms (pico de 667 ms no site). | Transform durante o gesto. | **PROVISÓRIA**, como a recomendação: arrastar, roda, pinça e botões + e − movem por `transform`; o desenho de verdade vem 150 ms depois do último evento ou, ao soltar o dedo ou o mouse, na hora. Focar zona e ver a obra inteira animam no compositor (Web Animations, 520 ms, mesmo caminho de antes) e desenham uma vez no fim. O `will-change` só vale durante o gesto. Efeito visível: ao aproximar, linhas e textos engrossam e ficam borrados até soltar; ao afastar, encolhem. |
| D-99 | O que aparece na borda durante o gesto (onde o desenho ainda não chegou) | fundo vazio / margem desenhada fora da tela / cópia leve por baixo | Sem nada, a borda ficava escura até o redesenho (até 0,8 s ao afastar com o touchpad). A margem (SVG maior que a tela) só cobre afastar até 2× e deixa o redesenho mais caro; afastar até a obra inteira continuaria com borda vazia. | Cópia leve por baixo. | **PROVISÓRIA**, como a recomendação: um `<canvas>` com a obra inteira (satélite, zonas e linhas por situação, sem nomes e sem pinos), em baixa resolução (0,75 pixel por pixel da tela com a obra inteira à vista), movido junto com o SVG. Custa ~7 ms e é refeito só quando muda o que ele mostra (cores, camadas, fundo, tamanho da tela). Parado, fica escondido atrás de um fundo opaco do desenho. Na borda, durante o gesto, a zona em foco aparece sem o realce. |
| D-100 | Clique no trecho e nós do Dados da obra | 1.436 caminhos invisíveis de 14 px e 1.188 nós sempre no SVG / cálculo do trecho mais perto e nós só onde aparecem | Os elementos invisíveis pesavam em cada redesenho; com eles e o tracejado por trecho, o Dados da obra tinha 5.550 elementos no SVG. | Cálculo e nós sob demanda; tracejado por zona. | **PROVISÓRIA**, como a recomendação: o trecho tocado é o mais perto até 7 px (metade do antigo caminho de 14 px), com a mesma prioridade de antes (nó e pino por cima; linhas sobrepostas, a de cima). Os nós existem de perto só na área visível com folga e, de longe, só os escolhidos. O tracejado vai num caminho por zona e situação. O Dados da obra caiu para ~310 elementos, e o Mapa iluminado para ~380. A mão do cursor sobre o trecho continua (cálculo a cada quadro com o mouse parado). |


## 10. Fluxo integrado: NF até a quarentena, o dia da equipe, cada etapa no mapa e o caminho até a medição (23/10/2026)

Guia: `relogio.py` (data de Brasília), `dados_obra.py` (o dia da equipe), `compras.py` (`sugerir_materiais`, `conferir_nf`, `aprovar_nf_sem_pedido`, `inspecionar_entrega`, `notas_a_receber`), `regras.etapa_trecho` e `planejamento.etapas_mapa` (o que acende), `servicos.caminho_medicao`, `verificar_trecho`, `ok_fiscalizacao` e `lancar_oks_pendentes`, `servicos.exigir_liberacao` e `fora_de_ordem` (a ordem), `web/notas.js` (`criarFilaNs`, o envio em lote). Roteiro para testar no site: `docs/ROTEIRO_DE_TESTE_MEDICAO.md`. Esquema v20 (`preparar_v20`).

Decisões do responsável (seção 4.1 do pedido):

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-101 | Menu Administrativo › Cadastro | manter / tirar | A esteira ficava escondida longe do mapa. | Tirar. | **DECIDIDA pelo responsável (23/10/2026):** a esteira vai para a ficha do trecho (D-114); `#esteira` leva ao Mapa iluminado. |
| D-102 | Menu Planejamento › Programação das equipes | manter / tirar | Duas telas para o mesmo plano. | Tirar. | **DECIDIDA:** o macro é o Cronograma (18 meses); o micro é o Dados da obra. `#prog` leva ao Dados da obra. |
| D-103 | Menu Planejamento › Check-in e check-out | manter / tirar | O almoxarife digitava um alvo só, sem ler a programação. | Tirar. | **DECIDIDA:** a liberação e a devolução ficam no Dados da obra. `#ponto` leva ao Dados da obra. |
| D-104 | O que é o Dados da obra | semana / dia | — | Dia. | **DECIDIDA:** equipe + trechos = o que a equipe executa naquele dia; o almoxarife libera as peças daquele dia; na hora, os trechos ficam "em execução hoje" e o pino da equipe aparece no Mapa iluminado e na tela Início. |
| D-105 | Onde a NF chega | Compras / almoxarife | O almoxarife não via a nota importada. | Almoxarife. | **DECIDIDA:** "Notas a receber" na tela Estoque e movimentos (conferir, o que chegou, aceitar ou recusar). |
| D-106 | O mapa mostra cada etapa | — | — | Sim. | **DECIDIDA:** NS do dia → "executado, aguardando verificação"; NS de cadastro → "cadastro de campo feito" (regras.etapa_trecho, D-118). |
| D-107 | Quando o trecho entra na medição | depois do OK interno / depois da verificação do supervisor | — | Depois da verificação. | **DECIDIDA:** o OK interno exige a verificação (D-112), e o caminho aparece na ficha ("Para entrar na medição"). |
| D-108 | Mapa do Dados da obra e barra lateral | — | — | — | **DECIDIDA:** tela cheia de verdade; o mapa não se move sozinho (vista guardada na sessão); zonas nunca cinzas e o primeiro toque em outra zona troca o foco; nomes completos; NS em lote (D-119); ordem obrigatória (D-20); menu fechado sem barra de rolagem. |

Padrões adotados (seção 4.2 do pedido), para você confirmar:

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-109 | Data da obra | UTC do servidor / Brasília | O PythonAnywhere roda em UTC: das 21h à meia-noite de Brasília o servidor já estava no dia seguinte, e o pino e o laranja da equipe liberada sumiam. | Brasília (`America/Sao_Paulo`) em todo o servidor. | **PROVISÓRIA**, como a recomendação: `relogio.py` (hoje e agora de Brasília, sem horário de verão desde 2019); carimbos novos em horário de Brasília no mesmo formato ISO, a partir de 23/10/2026. Os antigos (UTC) não são reescritos. |
| D-110 | NF sem pedido | recusar / aceitar com aprovação | Nota de material comprado na hora ficava fora do sistema. | Aceitar, com aprovação. | **PROVISÓRIA:** a conferência sugere o material de cada linha (código do produto = id do material; o de-para anterior do mesmo fornecedor; a descrição com os mesmos números e 60 % das palavras) e a pessoa confirma. Sem pedido, a nota fica marcada e precisa da aprovação de Engenharia ou Administração (outra pessoa, não quem importou) antes de o aceito ir para as equipes. Quarentena e inspeção iguais. Com pedido, a regra de sempre. O laudo só é obrigatório quando há recusa. |
| D-111 | NF da Caesb | compra / romaneio | A remessa de tubo da Caesb não é compra. | Romaneio. | **PROVISÓRIA:** a linha conferida para material de propriedade CAESB vira `ROMANEIO_CAESB` (documento "NF n (remessa Caesb)"), entra na compatibilização dos tubos, sem pedido e sem quarentena de compra. |
| D-112 | O que o OK interno exige | execução e fotos / também a verificação | O selo informado × verificado não impedia nada. | Também a verificação. | **PROVISÓRIA:** 100 % executado, as 3 fotos e **todos os intervalos efetivos do trecho verificados** (inclusive o cadastro de campo; quem informou não verifica). O supervisor verifica pela ficha, com as fotos que faltam no mesmo lugar. Nós (sem intervalos): fotos e execução, como antes. |
| D-113 | OK interno sem medição aberta | recusar / esperar a medição | Era recusado ("Nenhuma medição de teste cobrindo…"). | Esperar. | **PROVISÓRIA:** o OK fica registrado e a esteira anda; os lançamentos ainda não existem (`SEM_MEDICAO_ABERTA` na lista "medível com restrição") e entram uma vez só quando a medição de teste do período abrir (ou a próxima aberta, se a do período fechou), pelo `apropriacao.sincronizar` (D-95). Na Elegibilidade, o trecho aparece como "OK interno, espera a medição abrir". |
| D-114 | A esteira do cadastro | menu próprio / ficha do trecho | — | Ficha. | **PROVISÓRIA:** as ações (enviar, receber os arquivos, conferência interna, protocolo GDOC, memorando ESET, negar, reenviar) ficam na ficha do Mapa iluminado e do Dados da obra para quem tem `cadastro` (a conferência, para `conferir_cadastro`); a mesma ação pode valer para outros trechos marcados na mesma etapa. |
| D-115 | Ordem topografia → serviço → cadastro | alerta / bloqueio | — | Bloqueio (D-20). | **PROVISÓRIA no detalhe:** assentamento e escavação (apontamento, NS do dia, retificação) só sobre a liberação topográfica até a data; NS de serviço só sobre trecho liberado até a data da nota (nada é gravado se faltar); cadastro de campo só sobre o executado até a data: o resto é recusado, fica escrito na nota e só volta à mão ("Aplicar de novo"); a liberação que a execução já usou não é anulada. O legado conciliado só ganha posição. O legado fora de ordem é listado, nunca apagado, em Notas de serviço › "Fora de ordem (legado)". Fora da regra: a apropriação direta. |
| D-116 | Check-in com vários trechos | só o primeiro alvo / todos | O pino e o laranja só saíam no primeiro trecho. | Todos. | **PROVISÓRIA:** tabela `checkin_alvos` (v20), preenchida a partir de `checkins.alvo` e de `programacoes.checkin_id`, com a contagem conferida; pinos, `em_campo` e o laranja leem dela. |
| D-117 | Links antigos | erro / redirecionar | — | Redirecionar. | **PROVISÓRIA:** `#prog` e `#ponto` levam ao Dados da obra e `#esteira` ao Mapa iluminado, com um aviso curto. As rotas de API sem uso saíram, com os testes ajustados. |
| D-118 | O que acende no mapa e com que cor | — | — | — | **PROVISÓRIA:** da mais adiantada para trás: cadastro aprovado (verde, só com o memorando ESET) · cadastro em andamento (esteira 2 a 5A) · OK interno · pronto para o OK (completo, verificado e com fotos) · cadastro de campo feito · verificado (rosa: conferência interna, nunca o verde da Caesb) · executado, aguardando verificação (amarelo; "parcial" quando incompleto) · em execução hoje (laranja; vale até a NS do dia de hoje chegar) · liberado · não iniciado. A NS de serviço não acende nada (é o plano). |
| D-119 | NS em lote | uma por vez / lote | — | Lote. | **PROVISÓRIA:** até 20 arquivos por lote; o croqui e a planilha casam pelo número escrito neles e, na falta, pelo nome do arquivo; cada NS é registrada num pedido, em sequência, e a falha de uma não para as outras. A NS do dia usa a mesma fila. |
| D-120 | Busca de trecho | pedaço do nome / código inteiro | "TR1" casava com TR011, TR100 e com o TR001 de 70 PBs. | Código inteiro. | **PROVISÓRIA:** "TR1" é o TR001 de cada PB; zona e PB escritas filtram; o resultado traz o nome completo, DE, extensão e os nós, e o trecho pisca no mapa antes de ficar escolhido. |


## 11. Execução reorganizada: cada nota de serviço no seu lugar (23/10/2026)

Guia: `web/app.js` (`PAGINAS`, `paginaDe` e `mostrarPagina`, as páginas dentro da aba; `TELAS`, a ordem do menu), `web/notas.js` (`montarEnvioNs`, o envio de um tipo de NS numa página; `NS_DA_OBRA`), `web/index.html` (as abas `campo`, `notas`, `topografia` e `cadastro_campo`), `config/perfis.json` e `server.py` (`TIPOS_DA_TELA`). As regras de negócio não mudaram: o que cada NS grava, a ordem obrigatória e a medição são os mesmos.

Decisões do responsável (seção 4 do pedido):

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-121 | O que é o Lançamento do dia | NS do dia e lançamento solto / só o lançamento solto | A NS do dia ficava misturada com o apontamento à mão. | Só o lançamento solto. | **DECIDIDA pelo responsável (23/10/2026):** sem nota de serviço. Sai de lá tudo o que é NS (D-125). |
| D-122 | O que a aba Notas de serviço aceita | os quatro tipos / só as NS do campo da obra | — | Só as do campo da obra, com croqui. | **DECIDIDA:** a NS do dia e a de serviço de obra (D-123). Topografia e cadastro saem dela. |
| D-123 | Interferências e ocorrências | — | — | Como está. | **DECIDIDA:** sem mudança. |
| D-124 | Topografia e Cadastro de campo | uma página / duas páginas na mesma aba | O envio ficava em outra tela, longe do resumo. | Duas páginas. | **DECIDIDA:** Topografia: "Enviar NS de topografia" e "Resumo". Cadastro de campo: "Enviar NS de cadastro" e "O que foi feito". |

Padrões adotados (seção 4 do pedido), para você confirmar:

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-125 | "NS do campo da obra" | — | — | Dois tipos. | **PROVISÓRIA:** a NS do dia (o que a equipe executou, com croqui e clima) e a NS de serviço de obra (o plano da zona, com croqui; "não acende o executado"). Ficam em Notas de serviço, com os chips "NS do dia" e "Serviço de obra". A NS do dia usa o envio em lote (D-119) e o cartão de cada nota mostra o que foi lançado e o que foi para a fila da engenharia. A lista "Notas recebidas da obra" mostra só esses dois tipos (`TIPOS_DA_TELA["notas"]`). |
| D-126 | Quem vê a aba Notas de serviço | Engenharia e Administração / também encarregado e supervisor | O encarregado mandava a NS do dia pelo Lançamento do dia. | Também encarregado e supervisor. | **PROVISÓRIA:** EQUIPE e SUPERVISOR ganham a tela `notas`, só com a página NS do dia: o encarregado só da própria equipe (a equipe vem fixa); o supervisor, a Engenharia e a Administração escolhem a equipe. A página Serviço de obra continua só com `notas_servico`. As rotas e as permissões são as mesmas (`/api/ns/dia` com `campo`), e o encarregado não vê a NS do dia nem o PDF de outra equipe. A fila "NS do dia a conferir" é da Engenharia. O legado "Fora de ordem" passa a exigir `notas_servico` na rota, para não abrir para quem só ganhou a aba. O Almoxarifado, que tem `campo` e via o formulário da NS do dia no Lançamento do dia, não ganhou a aba e não envia mais a NS do dia (D-132). **Substituída pela D-134:** só a engenharia envia; as equipes não têm a aba. |
| D-127 | As páginas do Lançamento do dia | — | — | Quatro páginas. | **PROVISÓRIA:** Apropriação direta (`apropriacao`), Apontamento sem NS (o antigo "Sem nota de serviço (exceção)", com `lancar_sem_ns`, agora página própria), Fotos e soldas (o trecho ou nó pela busca com o nome completo ou pelo Mapa iluminado; `campo`) e Clima do dia (a equipe e os dois toques, gravados em `clima` pela rota `/api/clima`, onde a NS do dia grava; `campo`; o encarregado só a equipe dele). Cada perfil vê só as que pode usar. O "Lançar avanço" da ficha do trecho abre o Apontamento sem NS para quem tem `lancar_sem_ns` e Fotos e soldas para os outros. |
| D-128 | As páginas de Topografia e Cadastro de campo | — | — | Envio e resumo. | **PROVISÓRIA:** "Enviar NS" usa o mesmo componente de envio em lote e de conferência (`montarEnvioNs`, também usado no Serviço de obra), com o tipo fixo; a exceção sem NS fica no fim, recolhida e só para quem tem a permissão do tipo. "Resumo" e "O que foi feito" juntam a frente, os indicadores, as listas de sempre, as NS do tipo (ver, anular com motivo e, no cadastro, a parte recusada pela ordem com "Aplicar de novo") e "Ver no Mapa iluminado" para a frente escolhida. Os perfis Topografia e Cadastro, que só consultam, abrem direto no resumo. Tocar num trecho das listas leva quem registra à página de envio com o trecho escolhido na exceção; quem só consulta vê o trecho no Mapa iluminado. |
| D-129 | Páginas dentro da aba | — | — | Chips no topo, no endereço e lembradas. | **PROVISÓRIA:** um componente só (`PAGINAS`, `paginaDe`, `mostrarPagina`), nas quatro abas. Chips de 44 px que quebram a linha (390 px sem rolagem horizontal), escondidos quando o perfil só usa uma página. A página fica no endereço (`#topografia/enviar`, `#topografia/resumo`, `#cadastro_campo/enviar`, `#cadastro_campo/feito`, `#campo/apropriacao`, `#notas/dia`…) e funciona com voltar e avançar. Cada aba lembra a última página na sessão (`sessionStorage`, chave `mc-pagina-<tela>`, com `try/catch`). Link antigo sem página, ou com uma página que o perfil não usa, abre na primeira que ele usa. |
| D-130 | Botão "Enviar nota de serviço" e ordem do menu | manter / tirar; ordem | — | Tirar; a ordem do pedido. | **PROVISÓRIA:** o botão que levava da Topografia e do Cadastro de campo para Notas de serviço (`data-ns-enviar`) saiu: o envio é na própria aba. Menu Execução: Lançamento do dia, Notas de serviço, Topografia, Cadastro de campo, Interferências e ocorrências, Diário de obra, como proposto. |

Respostas do responsável (25/10/2026):

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-131 | Clima informado duas vezes no mesmo dia (Clima do dia e NS do dia) | o último vale / o primeiro vale / a NS vale | O último a gravar apagava o outro, sem aviso. | — | **DECIDIDA pelo responsável (25/10/2026): "a NS é a fonte principal; se não tiver nada lá, vale o que ele marcou".** O clima tocado no envio da NS do dia substitui o marcado em Clima do dia; sem toque, vale o marcado (sem clima nenhum, o envio é recusado). Depois que a NS do dia da equipe chega, o Clima do dia (e o apontamento sem NS) só preenche o turno vazio; mudar o gravado é correção da engenharia (`retificar_campo`), que já podia corrigir pelo apontamento. `notas_servico.gravar_clima`. |
| D-132 | Quem envia a NS do dia | encarregado, supervisor e almoxarifado (quem tinha `campo`) / sem o almoxarifado | O almoxarife via o formulário da NS do dia no antigo Lançamento do dia, e a rota aceitava. | — | **DECIDIDA pelo responsável (25/10/2026): "quem envia nota de serviço é a engenharia"; o almoxarifado não envia.** Permissão própria `ns_dia` (enviar e anular a NS do dia) para Engenharia, Administração, Supervisor e Equipe; o almoxarifado continua com `campo` (fotos, soldas e clima). Confirmado e ampliado na D-134: a NS do dia também é só da engenharia. |
| D-133 | O que é o Resumo da Topografia e o "O que foi feito" do Cadastro | — | — | — | **DECIDIDA pelo responsável (25/10/2026):** cada aba tem duas opções, subir a NS (o que foi feito) e um olhar macro dos números do que foi feito ou não. O resumo abre na obra inteira e mostra no topo o feito × falta da rede da frente, em metros, em % e numa barra: liberado × falta liberar (e os trechos sem nenhuma liberação); levantado × falta levantar no assentado (e o ainda não assentado). `terceirizadas.topografia` e `cadastro_campo` (`totais`). |
| D-134 | Quem envia e quem vê as notas de serviço | o encarregado envia a NS do dia da equipe / só a engenharia envia | A NS do dia era enviada pelo encarregado (seção 7, D-80 em diante) e, em nome da equipe, pelo supervisor. | — | **DECIDIDA pelo responsável (25/10/2026): "a nota de serviço é enviada pela equipe de engenharia; as equipes não têm acesso, apenas adm, engenharia, RH e supervisor de campo".** Enviar e anular qualquer NS, inclusive a do dia (escolhendo a equipe): Engenharia e Administração (`ns_dia` só para elas). Ver as notas (aba Notas de serviço, listas, PDFs e croquis): Administração, Engenharia, RH e Supervisor; o supervisor e o RH só consultam (a página NS do dia sem o formulário). Perfil novo **RH**, só com a consulta das notas (e o Mapa iluminado). As equipes e o almoxarifado não veem as notas: sem a aba, e no Diário de obra o resto do dia, sem a nota e o croqui. Quem informou o executado é quem enviou a NS (a engenharia); a verificação continua com outra pessoa (o supervisor). Os perfis Topografia e Cadastro continuam vendo as notas do tipo deles no resumo. |

## 12. Recebimento num toque e cores do Mapa iluminado (26/10/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-135 | Recebimento da nota fiscal | linha a linha (conferir, o que chegou, inspeção) / num toque, com "Registrar problema" | O almoxarife digitava cada item, e em quase toda nota o material chega certo. | — | **DECIDIDA pelo responsável (26/10/2026): "é pra dar só o ok, e um botão pra registrar uma observação caso não seja aceito, venha faltando algo ou com algum item estragado".** "Recebido conforme a nota" confere pelo material sugerido, recebe e aceita numa transação só; frete e serviço ficam fora do estoque sozinhos. "Registrar problema": o que chegou e o avariado por linha, com o texto obrigatório (motivo, laudo e observação da entrega); o que faltou continua a receber. A nota sem pedido continua esperando a aprovação de outra pessoa (D-110). O passo a passo antigo fica em "Conferir linha a linha". |
| D-136 | Cores do Mapa iluminado | as de antes / mais claras | As cores se destacavam pouco sobre o satélite escurecido. | — | **DECIDIDA pelo responsável (26/10/2026): cores mais claras, a mesma transparência.** O mesmo tom de cada situação, 35 % mais perto do branco (ex.: executado #F2C94C → #F7DC8B, OK interno #A77BF3 → #C6A9F7, cadastro aprovado #3FD68F → #82E4B6). As opacidades não mudam. Só o Mapa iluminado (`SITU` em `web/iluminado.js`); o Dados da obra tem a paleta dele. |


## 13. Medição e relatório mensal no modelo da Ankara (26/10/2026)

O modelo é o pacote mensal do Lago Sul (BM, juntada, memória de cálculo, cronograma FF, gráficos e relatório mensal) e
o BM oficial do Morro da Cruz (`planilhas/BM_MORRO_DA_CRUZ_REV04_IDENTIFICACAO_09-10-26.xlsx`). As 15 perguntas foram
respondidas antes de mexer no código. A medição (fase 1) está feita; o relatório mensal (fase 2) vem depois, porque ele
usa os números da medição.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-137 | Formato dos arquivos | Excel e Word / só Excel / PDF | — | Excel e Word. | **DECIDIDA pelo responsável (26/10/2026):** a medição em Excel, o relatório mensal em Word. |
| D-138 | A planilha da medição | com fórmulas / só valores | Com fórmulas, quem confere refaz a conta na própria planilha. | Com fórmulas. | **DECIDIDA pelo responsável (26/10/2026): com fórmulas, como no Lago Sul.** O pacote sai do próprio BM oficial, editado por dentro (`xlsx_modelo.py`): logos, estilos, impressão, os 4 gráficos e a cadeia de fórmulas do modelo ficam (nª MC → vertical → juntada → cronograma FF → gráficos). O arquivo pede recálculo completo ao abrir. |
| D-139 | Medição de teste | sem marca / marcada | — | Marcada. | **DECIDIDA pelo responsável (26/10/2026): "TESTE – NÃO OFICIAL" até a medição oficial ser liberada (D-56).** No título de cada aba, no cabeçalho de impressão de todas as páginas, no nome do arquivo e numa aba AVISOS DO TESTE no fim (o que o teste assume e o que ficou de fora). |
| D-140 | Reajuste | calcular / R$ 0,00 com aviso | O 1º aniversário (31/01/2026) é anterior à OS: toda medição teria reajuste, que depende de pedido. | R$ 0,00 com aviso. | **DECIDIDA pelo responsável (26/10/2026): R$ 0,00, "não pedido".** Na aba REAJUSTE a fração elegível de material e de serviço é 0 em cada medição até a do pacote, e a situação diz "NÃO PEDIDO NESTA MEDIÇÃO (R$ 0,00)". O total geral do BM é o P0. |
| D-141 | Administração local (4.1.1, R$ 1.304.685,94) | parcela fixa / proporcional ao faturamento | — | Proporcional, como no Lago Sul. | **DECIDIDA pelo responsável (26/10/2026): proporcional ao faturamento do mês (TR 14.6).** A folha da ADM do modelo faz a conta: % ADM = ADM ÷ (subtotal 01 do contrato − ADM); faturamento do mês = material + serviço sem BDI e sem a ADM; quantidade = faturamento × % ADM ÷ ADM. O sistema faz a mesma conta para a tela (`pacote_medicao.adm_local`). Lançamento direto no item da ADM é ignorado, com aviso. |
| D-142 | Fotos da memória de cálculo | o sistema escolhe / a engenharia escolhe / o sistema sugere e a engenharia troca | — | Sugere e troca. | **DECIDIDA pelo responsável (26/10/2026):** o sistema sugere as 6 fotos mais recentes dos trechos e nós do item; na tela Medição, "Pacote da medição", a engenharia toca nas fotos para trocar (até 6, na ordem do toque) ou volta à sugestão. Cada foto sai com o carimbo (data, hora, trecho, GPS, contrato) gravado numa faixa no pé dela. |
| D-143 | Justificativa técnica | no Excel / no sistema | — | No sistema. | **DECIDIDA pelo responsável (26/10/2026): no sistema, frase pronta ou texto livre** (até 600 caracteres), por folha. Frases prontas em `pacote_medicao.FRASES`. |
| D-144 | Item acima de 100 % do contrato | bloquear / deixar passar / pedir justificativa | — | Pedir justificativa. | **DECIDIDA pelo responsável (26/10/2026):** a medição só fecha com a justificativa escrita na folha do item, e a folha sai com "ADITIVO PENDENTE" na justificativa. O aviso também aparece na tela e na aba AVISOS DO TESTE. |
| D-145 | Dados fixos do contrato (OS, prazo, gestor, CREA…) | em cada relatório / numa tela de cadastro | — | Tela de cadastro. | **DECIDIDA pelo responsável (26/10/2026): tela "Dados do contrato", preenchida uma vez.** Fase 2 (relatório). Na medição, o número do contrato sai do parâmetro `contrato` (10239/2026) e o período vem da data da OS da aba REAJUSTE do modelo. |
| D-146 | Textos do mês (observações, próximas atividades, canteiro) | no sistema / no Word | — | — | **DECIDIDA pelo responsável (26/10/2026): completados no Word**, com os lugares marcados. Fase 2. |
| D-147 | Histograma de mão de obra | da programação / presença marcada no sistema | — | — | **DECIDIDA pelo responsável (26/10/2026): presença diária marcada no sistema (RH ou supervisor, por equipe).** Fase 2. |
| D-148 | Imagens fixas (mapa das zonas na capa, organogramas, canteiro) | a cada mês / uma vez | — | Uma vez. | **DECIDIDA pelo responsável (26/10/2026): enviadas uma vez.** A capa usa o mapa das zonas, como no relatório de conexões das 11 zonas (RC REV07), e não a ponte do Lago Sul. Fase 2. |
| D-149 | IDA/SAOB | incluir / deixar de fora | — | — | **DECIDIDA pelo responsável (26/10/2026): de fora.** |
| D-150 | Cronograma do Project | agora / depois | — | — | **DECIDIDA pelo responsável (26/10/2026): depois.** |
| D-151 | Cabeçalho do relatório | sem logo / com o logo da Ankara | — | Com logo. | **DECIDIDA pelo responsável (26/10/2026): com o logo da Ankara, como no relatório de conexões:** logo, contrato, nº do relatório e período. Fase 2. |

Padrões adotados na medição (para você confirmar):

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-152 | Medições anteriores no BM vertical | fórmula para a MC de cada mês / valor congelado | O comentário do modelo pede manter a fórmula de cada mês (uma aba nª MC por mês na pasta); isso repetiria todas as fotos de todos os meses no arquivo. | Valor congelado (SKILL §3.2). | **PROVISÓRIA:** a coluna de cada medição anterior recebe a quantidade como valor, congelada no fechamento (inclusive a ADM daquele mês); só a coluna do mês tem a fórmula para a nª MC. As memórias dos meses anteriores ficam nos pacotes de cada mês. **Decidida: D-242 (§41).** |
| D-153 | Memória de cálculo de cada trecho | estacas encadeadas (a final de uma linha é a inicial da próxima) / cada trecho da estaca 0 | Os trechos do Morro da Cruz não são uma rede contínua estaqueada. | Cada trecho da estaca 0. | **PROVISÓRIA:** em metro, trecho inteiro: estaca 0 + 0,00 até a estaca do fim (20 m por estaca), quantidade 1, sub-total = distância. Outras unidades: a quantidade direta (sub-total = quantidade) e o trecho, os nós e a extensão no ponto de referência. Mais de 66 linhas viram folhas de continuação com a mesma chave (o SUMIFS do vertical soma as duas). **Decidida: D-243 (§41).** |
| D-154 | Juntada impressa | como o modelo (A4 a 50 %, duas páginas de largura) / uma página de largura | — | Uma página de largura. | **PROVISÓRIA:** a juntada sai com as linhas dos itens sem medição no mês ocultas (grupos e subgrupos aparecem quando têm item medido), as colunas das outras medições ocultas e a impressão numa página de largura (A4 paisagem). O vertical e as outras abas imprimem como no modelo; cada folha da MC numa página. **Decidida: D-244 (§41).** |
| D-155 | Período no cabeçalho | o do sistema / o do modelo | O modelo calcula o período de cada medição pela data da OS (01/10/2026) e o prazo (540 dias), na aba REAJUSTE. | O do modelo, com aviso. | **PROVISÓRIA:** o cabeçalho mostra o período do modelo; se o período da medição no sistema for outro, o aviso diz os dois. **Decidida: D-245 (§41).** |
| D-156 | Equipe da folha da ADM | nomes fixos / do cadastro de usuários | — | Do cadastro. | **PROVISÓRIA:** na justificativa da folha da ADM, "EQUIPE ADMINISTRATIVA/ENGENHARIA DA OBRA" e os nomes ativos de Engenharia, Administração, Supervisão, Planejamento, Almoxarifado e RH, lidos do cadastro na hora de gerar (nada fica no modelo nem no repositório). **Decidida: D-246 (§41).** |
| D-157 | BM em `planilhas/` diferente do importado | gerar assim mesmo / recusar | As linhas do vertical vêm do BM importado. | Recusar. | **PROVISÓRIA:** o pacote confere o SHA-256 do BM em `planilhas/` com o último importado (`fontes_arquivo`) e recusa se forem diferentes. **Decidida: D-247 (§41).** |

Guia: `pacote_medicao.py` (dados e preenchimento), `xlsx_modelo.py` (edição do .xlsx por dentro), rotas `GET /api/medicao/pacote`, `POST /api/medicao/folha` e `GET /api/medicao/pacote/baixar`, tabela `medicao_folhas` (esquema v21, `preparar_v21`), testes `tests/test_pacote_medicao.py`.

## 14. Nota fiscal: sobe em Compras, aceite ou recusa no Estoque (27/10/2026)

Guia: `compras.conferir_nf` (`so_fora_do_estoque`), `compras.refazer_conferencia`, `compras.receber_nota` (`recusa` e `problema` com `aceito`/`recusado`), `compras.receber` (o recusado do tubo da Caesb), rotas `/api/nf/conferir`, `/api/nf/refazer-conferencia` e `/api/nf/receber`, `web/app.js` (`renderNotasReceber`). Testes: `TestRecebimentoNaLateral` em `tests/test_compras.py` e `test_nota_sobe_em_compras_e_e_recebida_pelos_botoes_da_lateral` em `tests/test_telas.py`. Os números continuam do D-169 porque o D-158 ao D-168 já foram usados no repositório MorrodaCruz_WebApp.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-169 | Nota conferida sem nenhuma linha para o estoque | aceitar e deixar "a receber" / recusar, salvo confirmação de que é só frete ou serviço | Conferir as linhas sem escolher o material (campo vazio = fora do estoque) deixava a nota "a receber" sem nada a receber, sem botão nem saída. | Recusar; com a confirmação, encerrar. | **CORRIGIDO:** a conferência sem material é recusada com a explicação; quem confirma que a nota é só de frete ou serviço a encerra na hora (nada a receber). As notas que já tinham ficado presas mostram **Refazer a conferência**, que as devolve a "a conferir" com as linhas como vieram (só quando não há material conferido nem entrega). |
| D-170 | Onde a nota sobe e como a entrega é aceita ou recusada | importar no Estoque e em Compras / só em Compras; no Estoque, "Recebido conforme a nota" e "Registrar problema" / três botões na lateral | O almoxarife importava e recebia na mesma tela, e a recusa da entrega inteira não tinha caminho. | Como pedido. | **DECIDIDA pelo responsável (27/10/2026):** a nota sobe só em **Compras e notas** (XML ou digitada), junto das solicitações e pedidos. Em **Estoque e movimentos › Notas a receber**, cada nota continua como era, com três botões na lateral (no celular, embaixo): **Aceitar a entrega** (verde: confere pelo material sugerido, recebe e aceita tudo); **Recusar a entrega** (abre o campo do porquê, obrigatório; tudo é entregue e recusado, nada entra no estoque, a nota é encerrada com a recusa como motivo e laudo); **Aceite ou recusa parcial** (em cada linha, o aceito e o recusado, e o porquê, obrigatório; o que não for nem aceito nem recusado não chegou e continua a receber). O tubo da Caesb recusado não entra no romaneio e não volta ao fornecedor pela devolução. A nota sem pedido toda recusada sai da lista: não há o que aprovar. |

## 15. Conferir é marcar; o que o sistema não reconhece é confirmado em Compras (27/10/2026)

Guia: `compras.sugerir_materiais` (`_medidas`, `_bitola_tubo_pead`, `candidatos`), `compras.confirmar_linhas`, `compras._pedido_automatico`, `compras.receber_nota`, `compras.painel` (`sugestoes`), rota `/api/nf/confirmar-linhas` (permissão `receber`), `web/app.js` (`renderNotasReceber`, `contarConferidas`, `renderNotas`, `linhaConfirmar`). Testes: `TestConferenciaPorMarcacao` e `test_confirmar_linhas_pela_engenharia` em `tests/test_compras.py`; `test_conferir_e_marcar_e_o_que_falta_e_confirmado_em_compras` em `tests/test_telas.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-171 | Quem diz o material de cada linha da nota e como o almoxarife confere | o almoxarife escolhe material e pedido linha a linha / o sistema reconhece e o almoxarife só marca; o que ele não reconhece, alguém da engenharia confirma | A tabela de conferência em Compras começava em "fora do estoque", não listava o tubo da Caesb e não reconhecia o tubo escrito como o fornecedor escreve ("TUBO PEAD PE100 DE63 PN10 SDR17"): as notas ficavam presas. Escolher material numa lista é trabalho que o almoxarife não vai fazer. | Marcar cada linha. | **DECIDIDA pelo responsável (27/10/2026):** em **Estoque › Notas a receber**, cada linha mostra o material que o sistema reconheceu, com uma caixinha; o almoxarife marca a que conferiu no caminhão (ou **Marcar todas**) e o verde **Aceitar a entrega** só libera com todas marcadas. Ninguém escolhe material nem pedido ali: o pedido é achado sozinho (o único pedido emitido do fornecedor com todos os materiais; nenhum ou mais de um, ou se ele não comporta a nota, a nota entra sem pedido e espera a aprovação da engenharia). O sistema reconhece pelo código, pela nota anterior do mesmo fornecedor (com o fator de antes), pelo tubo da Caesb pela bitola (a linha ou o emitente diz Caesb) e pela descrição (PE 100 e SDR 17 não contam como medida). A linha que ele não reconhece, ou com unidade diferente da do material e sem fator conhecido, fica **faltando a confirmação** na mesma aba **Compras e notas**: quem tem a permissão de receber (na prática, a engenharia) marca um dos materiais mais parecidos, outro material ou frete/serviço, e diz o fator quando a unidade é outra; a próxima nota do fornecedor já vem reconhecida. Até lá, a entrega pode ser recusada, mas não aceita. Uma linha reconhecida errada é corrigida ali mesmo (**Corrigir**). A nota só de frete ou serviço fecha no verde; a recusada sem nenhum material reconhecido é cancelada com a recusa como motivo. |

## 16. Pedir material, entrega por linha, satélite no Dados da obra e sugestões no apontamento (28/10/2026)

Pedido do responsável em 27/10/2026, implementado em 28/10/2026 (esquema v22; instalação em `docs/ATUALIZACAO_V22.md`). Estas decisões substituem as partes conflitantes de D-104, D-110 e D-171 e o pedido de 22/10 de mapa sem satélite; as anteriores ficam acima, como histórico.

Guia: `solicitacoes.py` (`catalogo`, `abrir`, `decidir`, `listar`, `vincular`), `recebimento.py` (`receber`, `materializar`, `confirmar`, `corrigir`), `importacao.preparar_v22`, `dados_obra._selecao`, `servicos.alvos_da_equipe_no_dia`, `web/solicitacoes.js`, `web/app.js` (`renderNotasReceber`, `renderNotas`, `carregarAlvosDoDia`), `web/planejamento.js`. Testes: `tests/test_fluxo_v22.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-172 | Pedido de compra | manter / tirar do fluxo | A nota fiscal já diz o que foi comprado; o pedido era digitação a mais e prendia a nota "sem pedido". | Tirar. | **DECIDIDA pelo responsável (27/10/2026):** saem a tela, as rotas e o pedido achado sozinho; as tabelas antigas ficam no banco. O fornecedor é cadastrado junto da nota (permissão `fornecedores`). Ligar a nota a uma solicitação aprovada é opcional e só marca "Chegou". |
| D-173 | Como pedir material | formulário com código / tela de toques | Quem pede é encarregado, supervisor, almoxarife ou engenharia; muitos não leem código nem descrição longa. | Tela de toques. | **DECIDIDA pelo responsável (27/10/2026):** tela **Pedir material**: tipo, tamanho e nome curto sem código (tirados da descrição; ajuste em `config/materiais_pedido.json`), busca, "Não achei: escrever ou tirar foto", quantidade no − e no +, zona ou frente por toque e observação opcional. Engenharia e administração aprovam num toque ou recusam com motivo; quem pediu não aprova o próprio pedido; o item escrito ou fotografado é identificado antes da aprovação. **Meus pedidos** com cor e texto. O encarregado pede só para a frente dele; quem é de campo não vê nota fiscal. |
| D-174 | Linha que o sistema não reconhece | trava o aceite (D-171) / entrega agora, identifica depois | A entrega chegava e não podia ser aceita até a engenharia confirmar a linha. | Entregar agora. | **DECIDIDA pelo responsável (27/10/2026):** o almoxarife marca todas as linhas (a desconhecida, pela descrição) e aceita. A reconhecida entra no estoque na hora; a desconhecida fica registrada na unidade da nota e entra quando a engenharia (`nf_confirmar`) diz o material e o fator, uma vez só, com a data e o recebedor da entrega. **Corrigir** devolve uma linha reconhecida errada à confirmação enquanto ela não entrou no estoque. A nota toda recusada é encerrada com a recusa, mesmo sem linha reconhecida. |
| D-175 | Nota sem pedido, aceita e não aprovada | continuar esperando a aprovação / liberar | O material ficava no almoxarifado sem poder ir para as equipes (a NF 18734 do teste). | Liberar. | **DECIDIDA pelo responsável (27/10/2026):** nota conferida, entrega aceita e almoxarife confirmado bastam. A migração v22 guarda o que foi liberado em `nf_liberadas_v22` e no relatório da importação, sem criar movimento nem aprovador. |
| D-176 | Fundo do mapa do Dados da obra | sem fotos (22/10) / satélite | Sem satélite, era difícil achar a rua. | Satélite. | **DECIDIDA pelo responsável (27/10/2026):** as fotos do Mapa iluminado, com o véu claro e as cores das situações mais claras. |
| D-177 | Escolher vários trechos | Ctrl + clique / pela zona escolhida | Ctrl não existe no celular e confundia no computador. | Pela zona. | **DECIDIDA pelo responsável (27/10/2026):** na obra inteira, mesmo aproximada, um trecho ou nó por toque; com uma zona escolhida, os toques somam e tiram. |
| D-178 | Nó de fim de rua | só o que liga dois trechos escolhidos / também a ponta de rua | O nó do fim da rua (tampão, por exemplo) não entrava e a peça ficava fora da liberação. | Também a ponta de rua. | **DECIDIDA pelo responsável (27/10/2026):** o nó em que só um trecho chega, em toda a rede vigente, entra sozinho se for nó da 06.2 vigente; sem peça na 06.2, não entra nem gera aviso. A ponta da seleção que continua noutro trecho não entra. |
| D-179 | Equipe que já vem escolhida | a primeira da lista ou a escolhida antes / a da zona | Programando a Zona 08, aparecia a EQUIPE ZONA 01. | A da zona. | **DECIDIDA pelo responsável (27/10/2026):** vem a equipe da frente dos trechos escolhidos; a escolha à mão vale até trocar de frente ou limpar a seleção. |
| D-180 | Apontamento sem NS | buscar trecho por trecho / os trechos do dia da equipe | O engenheiro digitava de novo os trechos em que a equipe pegou material. | Os trechos do dia. | **DECIDIDA pelo responsável (27/10/2026):** com a data e a equipe, aparecem os trechos e nós de todos os check-ins dela na data (abertos ou devolvidos), com "já lançado hoje"; o toque abre o formulário de sempre, e a busca continua. |
| D-181 | Lançar vários trechos a 100% de uma vez | um por um / em lote | Agilizaria o fim do dia, mas cada trecho tem motivo sem NS, liberação da topografia e intervalo próprios. | Em lote, com prévia e numa transação só. | **PROPOSTA**, não implementada: hoje cada botão abre o formulário de um trecho. |

## 17. Mapas: frente Subadutora, nós e caixas com forma e o Dados da obra com o desenho do HTML (29/10/2026)

Pedido do responsável em 28 e 29/10/2026, implementado em 29/10/2026. Não muda o banco. A D-184 revoga a D-176 no Dados da obra; a D-176 fica acima, como histórico.

Guia: `web/iluminado.js` (`ehSubadutora`, `zonaDoTrecho`, `TIPOS_NO`, `desenharNosIlu`), `web/planejamento.js` (`frentesDosNos`, `equipeDoTrecho`, `equipeDoNo`, `colorirPln`, `zonasPln`, `frentesPln`), `mapa_geral.geometria` (`cores_de`; por trecho `met`, `a` e `b`) e o bloco de código do `mapa/PLANTAS_..._REV02_EQUIPES.html` (`isSub`, `pipeFront`, `elementInFront`, `ELP`). Testes: `tests/test_telas.py` e `tests/test_fluxo_v22.py` (`TestMapaNoNavegador`).

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-182 | Quem executa as redes de DE 225 e 250 | a equipe da zona / a Equipe Adutora | Na 06.1, 96 trechos de DE 225 e 250 estão nas zonas (32 na Zona 05). Quem vai executar é a equipe da subadutora. | Equipe Adutora. | **DECIDIDA pelo responsável (28/10/2026):** a **Subadutora** é a adutora mais as redes de 200 mm pra cima: 132 trechos, cerca de 10,5 km. Ela sai das zonas e vira uma frente própria, nos dois mapas do sistema e no HTML do mapa base. A equipe que já vem escolhida (D-179) para esses trechos é a EQUIPE ADUTORA. O nó vai para a Subadutora quando liga um trecho dela. O nó que também liga um trecho da zona aparece nas duas frentes; nele, a equipe que vem é a da frente em foco. O `frente_id` do banco continua sendo a zona do local, então os relatórios por local não mudam. |
| D-183 | Nós e caixas no mapa | bola para tudo (o Mapa iluminado nem mostrava) / uma forma por tipo | No Mapa iluminado não dava para ver nem tocar nos nós e nas caixas. No HTML, todo dispositivo era um quadradinho. | Uma forma por tipo. | **DECIDIDA pelo responsável (28/10/2026):** o nó é bola. DF é triângulo invertido, VTF é triângulo, VM é quadrado, VRP é losango, MV é hexágono e HID é cruz. Vale no Dados da obra, no Mapa iluminado e no HTML do mapa base. No Mapa iluminado, os trechos continuam como estavam, porque mostram a evolução da obra. Os nós e as caixas ganham a cor da situação e o toque abre a ficha; a caixa aparece sempre, e o nó só de perto. |
| D-184 | Desenho do Dados da obra | o fundo do Mapa iluminado (D-176) / o desenho do HTML do projeto | O satélite escuro apagava as cores dos trechos e não ajudava a programar. | O desenho do HTML. | **DECIDIDA pelo responsável (28/10/2026):** o satélite sai de vez do Dados da obra, e o fundo fica a planta das PBs clara, cortada nos quadros. Os trechos têm a cor do diâmetro da legenda do projeto, a Subadutora mais grossa e o MND tracejado. A cor da programação do dia fica como opção na legenda. A barra **Frentes** traz Obra inteira, Zona 01 a 11 e Subadutora. Fora da frente escolhida não aparece trecho nem nó, e um véu branco cobre o resto. O trecho escolhido ganha contorno escuro. |

## 18. Foco por zona como no HTML e seleção só dentro da zona (29/10/2026)

Pedido do responsável em 29/10/2026. Não muda o banco. A D-186 revoga a D-177 (seleção na obra inteira) e a parte visual da D-184 (planta clara); a cor do diâmetro e a barra de frentes da D-184 continuam.

Guia: `web/iluminado.js` (`naFrenteIlu`, `opacidadeZonaIlu`, `recolorirIlu`, `alvoNaFrenteIlu`, `frentesDosNos`) e `web/planejamento.js` (`cliquePln`, `marcarTrecho`, `marcarNo`, `modoDesmarcar`, `opacidadeZona`, `copiaPln`). Testes: `tests/test_telas.py` e `tests/test_fluxo_v22.py` (`TestMapaNoNavegador`).

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-185 | O que se vê com uma zona em foco | as outras zonas com cor e clicáveis / só a zona escolhida | Com as outras zonas coloridas, os trechos vizinhos e o toque em outra zona tiravam o foco do que se está olhando. | Só a zona escolhida, como no HTML. | **DECIDIDA pelo responsável (29/10/2026):** vale para o Mapa iluminado e para o Dados da obra. Só a zona escolhida tem cor, trechos, nós, caixas e equipes. As outras zonas ficam sem preenchimento, sem trechos e sem nome, e não respondem ao toque; o contorno das zonas e o satélite continuam. Para sair: "Obra inteira", a janela Zonas ou, no Dados da obra, a barra de frentes. No Mapa iluminado nada mais mudou. |
| D-186 | Desenho e seleção do Dados da obra | planta clara e seleção na obra inteira (D-177, D-184) / igual ao Mapa iluminado, com seleção só na zona | Na obra inteira, um toque escolhia um trecho sem querer; o Ctrl não existe no celular; a planta clara cansava a vista ao lado do Mapa iluminado escuro. | Igual ao Mapa iluminado. | **DECIDIDA pelo responsável (29/10/2026):** o fundo é o do Mapa iluminado (satélite cortado nas zonas, com o fundo escolhido lá). Os trechos ficam na cor do diâmetro, com 0,75 px na obra inteira. Na obra inteira, o toque só abre a zona (o trecho tocado leva à frente dele). Na zona, cada toque escolhe um trecho ou nó, e tocar de novo não tira. **Desselecionar** é um modo: ligado, cada toque tira só o trecho (o físico inteiro) ou o nó tocado; tocar de novo no botão volta a escolher. **Limpar seleção** zera. A busca e "Ver a ficha completa" abrem a zona do trecho e o escolhem. |

## 19. Requerimentos de material em Compras e o almoxarifado no Estoque (29/10/2026)

Pedido do responsável em 29/10/2026. Não muda o banco. A D-187 muda a tela da D-173 (a decisão do pedido saiu de Pedir material) e só o lugar da transferência, do inventário e das reservas vencidas; as regras deles continuam.

Guia: `web/solicitacoes.js` (`carregarRequerimentos`, `solCard`, `solAcaoCard`), `web/app.js` (`carregarCompras`, `carregarInventarioEVencidas`, `carregarAlmox`) e `solicitacoes.listar` (`notas`, `falta`). Testes: `tests/test_telas.py` (`test_requerimentos_em_compras_e_transferencia_no_estoque`) e `tests/test_fluxo_v22.py` (`test_requerimentos_em_compras_falta_chegar_e_nota_ligada`).

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-187 | Onde o pedido de material é decidido e acompanhado, e onde fica o almoxarifado que estava em Compras | Pedir material com "Para a engenharia" e transferência, inventário e reservas vencidas em Compras / requerimentos em Compras e notas e o almoxarifado no Estoque | Quem compra não via os pedidos na tela das compras, e o que é do almoxarife (transferência entre equipes, contagem, reservas vencidas) estava na tela das notas. | Requerimentos em Compras e notas; almoxarifado no Estoque. | **DECIDIDA pelo responsável (29/10/2026):** em **Compras e notas**, **Requerimentos de material** mostra os pedidos aguardando a decisão, com Aprovar e Recusar para a engenharia e a administração (quem pediu não decide o próprio), e "Os já decididos" (recusado, chegou, cancelado). **A comprar** soma por material o aprovado que ainda não chegou (o pedido menos o aceito das notas ligadas), com a zona de destino e as solicitações, e lista cada requerimento com as notas ligadas. Quem abre Compras e notas (o almoxarife também) vê os pedidos da obra; só quem tem `compras_aprovar` decide e vê a foto dos outros. Em **Pedir material**, a engenharia vê quantos pedidos esperam e um botão para os requerimentos. **Transferência entre equipes, inventário e reservas vencidas** foram para **Estoque e movimentos**; `/api/inventarios` e `/api/reservas-vencidas` passaram a servir a tela `almox`. |

## 20. Revisão do código: regras que ficaram mais estritas (30/10/2026)

Pedido do responsável em 30/10/2026: revisar o código e corrigir os bugs. Não muda o banco. A lista completa das
correções, com o antes e o depois, está em `docs/CORRECOES_REVISAO_30-10-2026.md`; aqui ficam só as que mudam o que o
sistema aceita.

Guia: `apropriacao.apropriar`, `servicos.ok_fiscalizacao`, `compras._nf_repetida`, `servicos.estornar`,
`dados_obra.reservar`, `notas_servico.plano` e `web/notas.js` (`registrarTodas`), `servicos.congelar_medicao` e
`pacote_medicao._vertical_preencher`, `server.py` (`_gravar`). Testes: `tests/test_revisao_30_10.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-188 | Apropriação direta no item da administração local (6.2_4.1.1) | aceitar / recusar | A tela da medição somava a apropriação e o pacote no BM a ignorava (a ADM é proporcional, D-141): os dois valores não batiam. | Recusar. | **Correção (30/10/2026):** recusada, com a explicação da D-141. A recusa da ação é da revisão; a regra é a D-141, já decidida. |
| D-189 | Data do OK interno anterior ao serviço | aceitar qualquer data não futura / não antes do último serviço registrado | A data do OK escolhe a medição: um OK com data de antes do serviço punha o trecho numa medição de antes da obra existir. | Não antes do último serviço. | **Correção (30/10/2026):** recusa o OK com data anterior ao último intervalo efetivo do trecho (ou ao último apontamento do nó). |
| D-190 | Nota fiscal repetida sem a chave de acesso | só pela chave / também pelo fornecedor, número e série | A nota digitada sem chave (e depois o XML dela) entrava duas vezes e o material contava em dobro. | Também pelo fornecedor, número e série. | **Correção (30/10/2026):** mesma nota do mesmo fornecedor (número e série, sem os zeros da frente; série vazia vale para qualquer série) é recusada, com ou sem chave. Para lançar de novo, cancele a anterior. |
| D-191 | Estorno de movimento que tem caminho próprio | estornar qualquer um / só pelo caminho dele | Estornar uma metade da transferência criava ou sumia material com a equipe; estornar ajuste de inventário ou o tubo da Caesb de uma nota deixava a contagem e a nota contando o que saiu; estornar a retirada de um check-in já encerrado deixava aplicado sem retirada. | Pelo caminho de cada um. | **Correção (30/10/2026):** transferência = transferência de volta; ajuste de inventário = nova contagem; entrada de nota (inclusive tubo da Caesb) = pela nota; retirada de check-in encerrado = retificação do fechamento. A devolução ao fornecedor continua estornável e, estornada, sai das contas (saldo, a faturar, "A comprar"). |
| D-192 | Reserva de material no Dados da obra para hoje ou dia passado | aceitar / só dia futuro | Reserva de dia passado não era consumida por nenhum check-in e prendia o material de todas as equipes até alguém cancelar. | Só dia futuro. | **Correção (30/10/2026):** reserva só para dia futuro; para hoje, libere o material do dia. |
| D-193 | NS de topografia mais antiga registrada depois de uma mais nova | aceitar calado / avisar e registrar o lote na ordem das datas | A liberação ficava com a data posterior e o serviço entre as duas datas era recusado por "falta a liberação". | Avisar e ordenar o lote. | **Correção (30/10/2026):** o envio em lote registra da mais antiga para a mais nova; na leitura, aviso com os metros já liberados por NS de data posterior e o que fazer (anular a posterior e enviar as duas na ordem). A NS do dia continua na ordem do envio (pendência: o lote não sabe a data dela antes de enviar). |
| D-194 | Administração local das medições anteriores no pacote | recalcular a cada pacote / a do fechamento | Recalculada com o BM atual, a ADM de uma medição já fechada mudava quando o BM era revisado, contra a D-152. | A do fechamento. | **Correção (30/10/2026):** a quantidade da ADM é gravada no congelamento da medição e usada nos pacotes seguintes; medição fechada antes desta versão continua recalculada (não há o que congelar). O pacote avisa quando uma medição anterior fechou com outra revisão do BM. |
| D-195 | Usuário preso à equipe que manda o pedido sem a equipe | gravar sem equipe / valer a equipe do usuário | Solda e ocorrência lançadas pelo encarregado sem `equipe_id` ficavam sem equipe, fora do diário dele. | A equipe do usuário. | **Correção (30/10/2026):** para quem é preso à equipe, o servidor sempre grava a equipe dele (outra equipe continua recusada). |


## 21. Menu novo, requisição sem aprovação, inventário na hora e uma etiqueta por equipe no mapa (03/11/2026)

Pedido do responsável em 03/11/2026: tirar a aprovação que só aumentava a burocracia, dar a cada coisa um lugar
explícito (aba › subaba › página) e preferir páginas dentro das subabas a mais subabas. Não muda o banco: a requisição
APROVADA de antes vale como aberta, a RECUSADA aparece como cancelada e a contagem de inventário que esperava aprovação
(CONTADO) ainda pode ser aplicada ou descartada por outra pessoa.

Guia: `solicitacoes.py` (`identificar`, `cancelar`, `_cobertura`, `listar`), `compras.py` (`REQ_ABERTA`,
`registrar_contagem`, `dar_ciencia_inventario`), `config/perfis.json`, `web/app.js` (`TELAS`, `PAGINAS`, `podeAba`,
`TELAS_ANTIGAS`), `web/index.html` (as seções com `data-pagina`), `web/solicitacoes.js` (`solCard`, `renderSolPedidos`)
e `web/iluminado.js` (`equipesDoDia`, `escalarEquipes`, `focarEquipe`). Testes: `tests/test_fluxo_v22.py`
(`TestSolicitacoesHTTP`), `tests/test_compras.py` (`test_inventario_ajusta_na_hora_e_outra_pessoa_da_ciencia`),
`tests/test_telas.py` (`test_menu_d199_quatro_abas_onze_subabas_e_paginas`, `test_requisicoes_em_compras_e_estoque_em_paginas`)
e `tests/test_execucao.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-196 | Aprovação da requisição de material (muda a D-187) | engenharia ou administração aprova ou recusa / sem aprovação | A aprovação era uma etapa a mais entre o pedido e a compra. | Sem aprovação. | **Decidido pelo responsável (03/11/2026):** a requisição nasce **aberta** em Almoxarifado › Compras › Requisições. Com a nota fiscal ligada a ela (Compras › Notas fiscais), fica **aguardando a entrega**; com a entrega aceita no Estoque, **recebida**. A nota que traz só uma parte deixa a requisição aberta, com o resto "sem nota"; o recusado na entrega e o devolvido ao fornecedor voltam a faltar. **Cancelar** pede o motivo: quem pediu cancela a própria; a engenharia e a administração (`requisicoes_cancelar`), qualquer uma. O item pedido por foto ou descrição é identificado no próprio cartão por quem compra (`nf_confirmar`), sem travar nada. Sai a lista "A comprar" e a permissão `compras_aprovar`. |
| D-197 | Ajuste de inventário | outra pessoa aprova antes de mudar o saldo / o saldo muda na contagem e outra pessoa dá ciência | A contagem ficava parada esperando a aprovação. | Ajusta na hora; outra pessoa dá ciência. | **Decidido pelo responsável (03/11/2026):** a diferença entra no saldo na hora da contagem (motivo opcional; a contagem que deixaria reserva sem cobertura continua recusada). A engenharia ou a administração (`inventario_ciencia`) dá ciência depois, sem mudar nada; quem contou não dá ciência do próprio ajuste. Correção de contagem errada: nova contagem (D-191). |
| D-198 | Quem diz qual material é a linha da nota que o sistema não reconheceu | só a engenharia / também o almoxarife | A linha esperava a engenharia para entrar no estoque. | Também o almoxarife. | **Decidido pelo responsável (03/11/2026):** o almoxarifado ganha `nf_confirmar`; quem digitou a nota continua sem poder conferi-la (D-171). |
| D-199 | O menu | 4 abas e 16 subabas / 4 abas, 11 subabas e páginas dentro delas | Subabas com um painel só e páginas com 10 ou 11 painéis. | 11 subabas com páginas. | **Decidido pelo responsável (03/11/2026):** **Mapa iluminado**; **Execução**: Lançamento do dia (+ Interferência), Notas de serviço (NS do dia, Serviço de obra, Topografia, Cadastro) e Diário de obra (Resumo do dia, Programação e check-in, Ocorrências); **Almoxarifado** (era Planejamento): Programação (era Dados da obra: Programar o dia, Conciliar), Estoque (Dia, Receber, Saldo e movimentos, Inventário e transferência, Tubos Caesb) e Compras (Requisições, Notas fiscais, Fornecedores); **Administrativo**: Medição (do mês, Conferência, Teto e restrição, Base de custo), Equipes, Relatórios, Projeto e cronograma (LEV + o cronograma do Project) e Usuários e histórico. As telas de permissão do `perfis.json` continuam as mesmas (o servidor confere igual); a subaba abre para quem abre uma das telas que viraram página dela. O link salvo de uma tela antiga abre o lugar novo, com um aviso. |
| D-200 | Como o mapa mostra onde cada equipe está | um pino em cada trecho e nó do check-in / uma etiqueta por equipe e o contorno dos trechos do dia / só o contorno / pino que se junta no zoom | Uma equipe com 25 alvos punha 25 bolinhas no mapa. | Etiqueta e contorno. | **Decidido pelo responsável (03/11/2026):** no Mapa iluminado e na Programação, uma etiqueta por equipe ("01 · 22 trechos e 3 nós") no alvo do dia mais perto do centro deles, e um contorno laranja largo e claro por baixo dos trechos e nós do dia. No Mapa iluminado, o primeiro toque na etiqueta aproxima a área da equipe e o segundo abre a lista do dia; na Programação, o toque abre o dia da equipe. No desenho do Início, um ponto por equipe. |

## 22. Conferência do mapa com os levantamentos e as coordenadas reais na ficha (03/11/2026)

Pedido do responsável em 03/11/2026, com o print de trechos que não existem perto do reservatório. Não muda o banco.
Relatório completo: `docs/MAPA_CONFERENCIA_03-11-2026.md`.

Guia: `mapa_geral.py` (`CORRECAO_VETOR_M`, `_corrigir_vetores`), `coordenadas.py`, `servicos.detalhe` (`coordenadas`),
`dados_obra.selecao` (`_coordenadas`) e `web/app.js` (`coordTxt`, `pontasTxt`), `web/iluminado.js` (`abrirFicha`),
`web/planejamento.js` (`coordSel`). Testes: `tests/test_coordenadas.py`, `tests/test_topologia.py` e `tests/test_telas.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-201 | O vetor da PB25 deslocado no HTML e as coordenadas na ficha | deixar a pendência / corrigir só o que a tela desenha · ficha sem coordenada / com as coordenadas reais | A visão geral mostrava cópias fora do lugar de 3 trechos (TR031 e TR032 da PB22 e TR001 da PB25), a 37,7 m do lugar: pareciam trechos que não existem. | Corrigir na tela e mostrar as coordenadas. | **Decidido pelo responsável (03/11/2026):** a tela leva o vetor da PB25 1,81 m para leste e 37,68 m para sul (medido contra a PB22 nos mesmos trechos; resíduo médio de 3 cm). O HTML do projeto não é alterado e a foto da PB25 fica onde estava. A ficha do trecho mostra as duas pontas (nó, E e N da 06.1 e "abrir no mapa") e a do nó, E e N da 06.2, como no HTML do projeto. Conferência: sistema = 06.1 nos 12 DE (110.686,03 m); desenho 0,12 % abaixo da linha da 06.1; BM 533,17 m acima, já explicado na conciliação de 17/10 (pendentes: os 78,25 m de DE 160 e o DE 125 no item 5.8.37). |
| D-202 | Trecho com uma parte em VCA e outra em MND, sem nó entre elas (muda a D-187 da topologia, decisão 9.1 de 20/10/2026) | um só trecho físico / dois trechos | Juntos, o pedaço MND (outro método, outra equipe, itens 5.16.x do BM) aparecia como um trecho só com o VCA ao lado. | Dois trechos. | **Decidido pelo responsável (03/11/2026):** as 5 junções no "LIMITE DA TRAVESSIA MND" passam a NAO_JUNTAR em `config/topologia.json`; as 4 travessias da 06.1 (Zona02_PB04_Rede_TR036, Zona09_PB13_Rede_TR012, Zona09_PB16_Rede_TR002 e TR021; 291,26 m, DE 63) ficam sozinhas no trecho físico, e o limite do MND deixa de ser pendência "ponta sem conexão". A divisa de zona continua juntando. **A NS que passa pelo limite** (de um nó do VCA a outro, atravessando o MND) vira um segmento por trecho físico: a distância da NS é dividida na proporção do projeto; na NS do dia mais curta (execução parcial), ela enche os trechos na ordem e para onde a execução parou (`topologia.limites_mnd`, `notas_servico._dividir_mnd`). **Conferido nas 25 PBs (03/11/2026):** pelos rótulos "MND L=…" e pelo símbolo do MND (o contorno duplo em volta do tubo), o projeto marca só essas 4 travessias; nenhum trecho VCA tem o símbolo. **Em aberto:** o BM tem 6.978,95 m de MND em 7 diâmetros (DE 63 a 315), e 6.687,69 m deles não têm lugar no desenho. |

## 23. Revisão da identificação do BM REV04 (04/11/2026)

Pedido do responsável em 04/11/2026: o 5.14.3 (portão de veículos padrão Caesb), medido na 1ª medição, aparecia como
"TUBO". Relatório: `docs/BM_REVISAO_IDENTIFICACAO_04-11-2026.md`.

Guia: `planilhas/BM_MORRO_DA_CRUZ_REV04_IDENTIFICACAO_09-10-26.xlsx` (colunas B a L da principal e F a P da vertical),
`config/controles.json` (CTRL-02) e `nuvem.py` (`planilhas_novas`, `_atualizar_demonstracao`). Testes:
`tests/test_bm_identificacao.py` e `tests/test_nuvem.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-203 | Identificação da Ankara no BM que não diz o que é o item | deixar / corrigir na planilha do repositório e no site | A descrição curta e o tipo vão para o pacote da Caesb, para a apropriação e para as buscas do sistema: "TUBO" no portão, "CAIXA D'ÁGUA" no hidrante, "HIDRÔMETRO" no kit cavalete. | Corrigir. | **Pedido pelo responsável (04/11/2026):** 23 itens corrigidos nas duas abas (descrição curta, tipo, diâmetro, material e grupo Ankara). Código, descrição e unidade da Caesb, quantidade, preço, classificação e fórmulas não mudam (P0 igual). O BM novo tem outro SHA-256: conjunto de controles novo, CTRL-02, com os mesmos valores do CTRL-01 e a aprovação PENDENTE (D-01). A demonstração na nuvem se reimporta sozinha ao recarregar quando uma planilha do repositório muda; se reprovar, abre como estava. **A confirmar com a Caesb:** as unidades do 1.14.31 (M), 1.14.57 (pç) e 1.16.1 (M). |

## 24. A 1ª medição pela apropriação direta (04/11/2026)

Pedido do responsável ao simular a 1ª medição no site: as apropriações tinham entrado com a data do registro
(03/11/2026), e não com a data do serviço (outubro). A busca mostrava o mesmo item várias vezes. Itens que estão na base
de custos da Caesb apareciam "a aprovar".

Guia: `apropriacao.py` (`corrigir_data`), `schema.sql` (`apropriacao_correcoes`, esquema v23, `importacao.preparar_v23`),
`regras.origem_codigo` (`FORMATO_CAESB`) e `web/apropriacao.js` (`aprGrupo`, "Corrigir data"). Teste:
`tests/test_apropriacao.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-204 | Data errada numa apropriação direta | só estorno e lançamento novo / corrigir a data | Com a data do registro, a apropriação cai na medição do mês seguinte, e relançar obriga a mandar as fotos de novo. | Corrigir a data, sem apagar nada. | **Pedido pelo responsável (04/11/2026):** "Corrigir data" em cada apropriação. Pede a data do serviço e o motivo; a data de antes fica em `apropriacao_correcoes` e aparece no cartão. Item, quantidade e evidências ficam. Parada, a apropriação vai sozinha para a medição de teste aberta da data nova. Já proposta numa medição, só muda se a data nova for da mesma medição: fechada nunca muda (D-16), e trocar de medição continua sendo estorno. Na busca, cada resultado diz o orçamento parcial ("Canteiro · serviço (1.2)", "Redes · serviço (2.2)"…), e o do grupo escolhido vem primeiro: o mesmo item do BM está em vários orçamentos parciais da vertical. |
| D-205 | Códigos do BM com "X" (muda a D-91) | provisórios, a aprovar / da base Caesb | Os 14 códigos com X (16 itens da vertical, como 8008508024X238, o plano de resíduos) ficavam "a aprovar", e a medição os segurava. | Base Caesb. | **Decidido pelo responsável (04/11/2026), com a base de custos da Caesb:** os 14 estão no orçamento da Caesb desta obra (juntada 1426, Tabela de Engenharia DF, data-base 01/2025: orçamento sem desoneração, curva ABC e orçamentos parciais), com o mesmo preço do BM; o 8008508024X238 também foi conferido no sistema de custos da Caesb. São aprovados, origem "base Caesb". Provisório agora é só o código vazio ou fora dos formatos da Caesb (como "A DEFINIR", numa revisão futura do BM); o registro do código oficial continua para esse caso. |
| D-206 | As fotos da apropriação direta na memória de cálculo | só fotos dos trechos e nós / também as evidências da apropriação | As 5 folhas da 1ª MC saíam com "0 foto(s)" e "sem foto na galeria", embora cada apropriação tivesse fotos: a galeria só procurava fotos dos trechos e nós, e a evidência da apropriação fica nos documentos. | Usar as evidências. | **Pedido pelo responsável (04/11/2026):** as imagens anexadas às apropriações da gaveta 5 são candidatas da galeria da folha do item (sugeridas, as 6 mais recentes; a engenharia troca). O carimbo da foto diz "APROPRIAÇÃO Nº n · data". PDF não entra na galeria: é imagem só (um plano em PDF precisa de uma foto ou print para a galeria). `pacote_medicao._candidatas_apropriacao` (id negativo = documento), `_bytes_foto`. |


## 25. O relatório mensal em PDF, no lugar da planilha da tela Relatórios (04/11/2026)

Pedido do responsável, depois do RM 01/2026 REV01 montado à mão: "qnd eu peço o relatório do mês no site é pra sair um
pdf como esse e num um xlsx". O RM REV01 tem os capítulos do RM do Lago Sul e o visual do relatório de conexões.

Guia: `relatorio_mensal.py` (dados e capítulos), `pdf_simples.py` (o PDF sem dependência nova), `config/relatorio_mensal.json`
(dados de empresa e de contrato, sem dado pessoal), `server.py` (`/api/relatorios/mensal`), `web/index.html` e `web/app.js`
(tela Relatórios). Testes: `tests/test_relatorio_mensal.py` e `tests/test_relatorios.py`.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-207 | O arquivo da tela Relatórios | planilha (MATERIAIS, AVANÇO, PENDÊNCIAS, FALTANTES) / o relatório mensal em PDF / os dois | A planilha não servia para mandar à Caesb. O RM era montado à mão, em Word. | Trocar pelo PDF. | **Pedido e escolhido pelo responsável (04/11/2026):** o botão "Exportar .xlsx" e a rota `/api/relatorios/exportar` saíram. A tela tem a escolha da medição e o botão "Relatório mensal (PDF)" (`GET /api/relatorios/mensal?id=`, tela Relatórios, auditado). O período é o da medição escolhida. O PDF sai pronto, sem passar pelo Word (muda a D-146). Os painéis da tela (avanço, pendências, ciclo do material) continuam iguais. |
| D-208 | Conteúdo e fontes do PDF | só o que tem no sistema / com dados digitados no mês | O RM tem dados que o sistema ainda não guarda. | Tudo do banco; o resto PENDENTE. | **Escolhido pelo responsável (04/11/2026):** capítulos do Lago Sul (1 a 19), visual do relatório de conexões (capa com o mapa das zonas, cabeçalho com o logo e 3 campos, Arial Narrow, títulos vinho, tabelas azul-marinho, borda dupla). Valores e itens como o pacote no BM REV04 (juntada, ADM proporcional); previsto da aba GRÁFICOS do BM; semanas como no modelo (a 1ª leva os dias antes da 1ª segunda-feira); equipes, efetivo, funções e máquinas pelo check-in; tubos da Caesb pelo almoxarifado; locação, cadastro aprovado e execução por diâmetro; mapas vetoriais do traçado (capa, figura 01, croqui de cada semana com zoom, mapa iluminado); **todas as fotos do mês** (campo e apropriação direta, 6 por página, até 60, com o carimbo). CNO, vigência, responsáveis, layout e instalações do canteiro saem PENDENTE em amarelo (a tela "Dados do contrato" da D-145 fica para depois). IDA e SAOB entram como no RM REV01, sem vistoria registrada (muda a D-149). Medição de teste sai marcada "MEDIÇÃO DE TESTE – NÃO OFICIAL" em toda página (D-56). |

## 26. Fundo contínuo de ruas e enquadramento da prancha 01 (04/11/2026)

Após ler os PRs #2, #6, #7, #9, #15 a #18 e #22 a #25, o responsável confirmou que as cores e opções atuais devem
continuar: situação no Mapa iluminado; diâmetro ou programação do dia na Programação. Esta decisão troca o fundo padrão
e amplia a área visível. Preserva as interações da D-185/D-186, a frente Subadutora, os nós automáticos, a equipe da
zona, as etiquetas por equipe, a correção PB25 (D-201) e a separação MND/VCA (D-202).

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-209 | Fundo e área dos mapas do webapp | satélite recortado nas zonas / ruas contínuas no retângulo da prancha 01 | O recorte deixava áreas sem fundo e não mostrava o canteiro no contexto da obra. | Ruas contínuas gratuitas. | **Decidido pelo responsável (04/11/2026):** Mapa iluminado e Almoxarifado › Programação usam OpenStreetMap online como padrão, inclusive fora das zonas; sem custo, chave, biblioteca nova, curvas de nível ou imagens estáticas do CAD. O limite vem do viewport 381C4 do layout 01 do DWG, registrado em `config/mapa_contexto.json`. A visão geral mostra esse retângulo inteiro; no formato da tela sobra só a margem necessária para encaixá-lo. O centro e o zoom são limitados à prancha, inclusive na vista salva, busca e animações. O polígono A–F do canteiro vem do DWG; toque/teclado só destaca e aproxima, sem mudar a seleção ou abrir operação. O fundo não é o serviço Esri autenticado do AutoCAD: usa o OpenStreetMap público, para cumprir custo zero. Zonas suaves e cores atuais preservadas; contorno sob os traços claros mantém a leitura. Satélite escuro/claro e sem fundo continuam como alternativas. Depende de internet; sem fundo disponível a rede continua utilizável e o aviso permite tentar novamente. |

O navegador pede somente tiles da vista atual, quando o gesto termina, com cache HTTP normal e atribuição visível.
Não há proxy no PythonAnywhere, download offline, arquivo de tiles, pré-busca de níveis nem pedido da cópia leve do gesto.
A projeção do fundo é Web Mercator → SIRGAS 2000 / UTM 23S → desenho REV02. A rede não é redesenhada a partir do DWG;
o HTML de origem, as linhas da 06.1, a topologia, as quantidades e o banco não mudam.

Guia: `docs/MAPA_RUAS_PRANCHA01.md`; `mapa_contexto.py`, `web/mapa_fundo.js`. Testes de projeção, limites e canteiro:
`tests/test_mapa_fundo.py`; regressões das seleções, frentes e PB25 nos testes existentes.

## 27. NS de topografia com o bloco "LIBERAÇÃO TOPOGRÁFICA" (05/11/2026)

Pergunta do responsável ao enviar as NS de teste 7001 a 7012: por que todas ficaram "precisa conferir"? A leitura estava
certa (todos os segmentos casaram sozinhos com os trechos), mas a conferência do tipo procurava a palavra TOPOGRAFIA
dentro do bloco, e o bloco dizia "LIBERAÇÃO TOPOGRÁFICA": falso aviso "confira o tipo".

Guia: `notas_servico.py` (`RAIZES_TIPO`, `tipo_confere`). Teste: `tests/test_notas_servico.py`
(`test_bloco_liberacao_topografica_confere_com_topografia`).

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-210 | Como o tipo escolhido confere com o bloco da NS | a palavra inteira (TOPOGRAFIA, CADASTRO) / a raiz da palavra | Com a palavra inteira, toda NS de "LIBERAÇÃO TOPOGRÁFICA" (ou "CADASTRAL") pede conferência sem motivo. | A raiz. | **Correção (05/11/2026):** TOPOGRAF ou LOCAÇÃO para topografia; CADASTR para cadastro. Bloco vazio não gera aviso. Bloco de outro tipo continua avisando ("CADASTRO" na aba de topografia, e o contrário). Conferido com as NS 7003 a 7007 enviadas: sem aviso, todos os segmentos automáticos, e o registro grava 20.316 m de liberação sem pendência. |

## 28. Contraste das etapas no Mapa iluminado (05/11/2026)

O responsável mostrou a topografia quase invisível sobre o fundo de ruas e pediu para distinguir facilmente cada
trabalho já registrado. Esta decisão atualiza a apresentação da D-209, depois dos PRs #29 e #30.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-211 | Leitura das etapas do Mapa iluminado | tons pastel e traços iguais / cores saturadas e destaque do trabalho registrado | O azul-claro da liberação se confundia com as zonas e o fundo de ruas. | Cores fortes, traço contínuo mais largo para etapas registradas e contorno de contraste. | **Decidido pelo responsável:** topografia em azul forte; execução em laranja; informado em amarelo-ocre; verificado em rosa; cadastro de campo em ciano; pronto em branco com borda escura; OK interno em roxo; cadastro em andamento em lilás; aprovação Caesb em verde. Não iniciado continua cinza, fino e tracejado. O contorno funciona em Ruas, satélite claro/escuro e sem fundo, também na cópia leve do gesto. A legenda e os nós usam a mesma paleta. Não muda o cálculo das etapas, verificação, aprovações, filtros, foco/seleção, equipe, topologia ou as cores DE/programação de Dados da obra. |

Código: `web/iluminado.js`, `web/mapa_fundo.js`, `web/app.css`. Conferência visual e de interação:
`ferramentas/desempenho/conferir_contraste_iluminado.cjs`. Verde continua exclusivo do cadastro aprovado pela Caesb;
cadastro de campo não cria aprovação nem verificação.

## 29. Cadastro manual das equipes e composição (05/11/2026)

O responsável definiu seis equipes iniciais no planejamento: duas Ankara, duas Empreiteiro 1 e duas Empreiteiro 2.
Pediu criar cada equipe e designar os membros, permitir mais equipes no futuro e excluir todas as equipes atuais.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-212 | Equipes da obra | uma equipe automática por zona / equipes criadas e compostas pelo usuário | Zonas e equipes estavam misturadas; importar o projeto recriava equipes e sugeria uma equipe pelo código da zona. | Cadastro manual independente das zonas. | **Decidido pelo responsável (05/11/2026):** o cadastro inicia sem equipes ativas. Nenhuma das seis é criada automaticamente. Engenharia/Administração cria cada equipe escolhendo Ankara, Empreiteiro 1 ou Empreiteiro 2 e designa os integrantes; siglas sequenciais A1, A2… / E1.1, E1.2… / E2.1, E2.2…, sem limite de duas por empresa. Equipe sem integrantes não recebe programação, liberação, NS do dia ou lançamentos novos. Todas as equipes anteriores saem das opções de novos serviços, preservando suas referências históricas. Reimportar planilhas não cria ou restaura equipes. |

Esquema **v24**: `frentes` guarda as zonas/Subadutora/CH do projeto; as referências de `trechos`, `atividades` e
`solicitacao_detalhes` passam a ela. A migração confere a cópia e a integridade, preserva os IDs, os lançamentos e as
presenças anteriores e marca as equipes antigas como excluídas. Não atribui lançamentos antigos às novas equipes.
Exclusão posterior também retira a equipe das operações sem apagar histórico. Os códigos não são reutilizados.

Em **Equipes › Integrantes e máquinas**, criar a equipe, designar pessoa já cadastrada ou cadastrar nome/função e
adicionar as máquinas. Uma pessoa pertence a uma equipe por vez; retiradas e mudanças exigem encerrar o check-in em
que ela está presente. O login do encarregado continua vinculado em **Usuários e histórico**. Engenharia/Administração
mantêm a permissão `equipes`; nenhum acesso novo foi concedido ao campo ou ao RH.

Na Programação, uma equipe nova é escolhida explicitamente; não é inferida do nome da zona (substitui a sugestão
automática da D-179 para o cadastro novo). As siglas completas aparecem nas etiquetas dos mapas, inclusive E1.1/E1.2.
Os pedidos do encarregado continuam limitados às frentes programadas para a sua equipe ou com check-in aberto.

Guia: `docs/EQUIPES_CADASTRO_MANUAL.md`; `equipes.py`, migração em `importacao.preparar_v24` e `web/equipes.js`.
Testes: `tests/test_equipes.py` e regressões do campo, importação, programação, NS e permissões.



## 30. Nota de serviço significa execução (05/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-213 | Envio da nota de serviço da equipe | separar plano da zona e NS do dia / um envio que informa execução | Uma nota aceita como planejamento não acendia o executado no mapa. | Uma única página Nota de serviço, com equipe e clima. | **Decidido pelo responsável:** se enviou a nota de serviço, o serviço já foi executado. Revoga a divisão da D-125 para o novo envio da obra. PDF + croqui registram execução informada, conforme os intervalos e etapas lidos; o mapa e a lista do supervisor usam esses registros. Topografia e Cadastro conservam seus fluxos. Notas antigas sem execução ganham Registrar execução, reaproveitando anexos após a escolha explícita de equipe e clima. Nenhuma execução, verificação ou aprovação é inventada. |

Esquema **v25**: `ns_execucoes_origem` vincula o original histórico `SERVICO` ao registro `EXECUCAO`, com autor e data.
A migração só cria a tabela. Original e anexos permanecem; repetir a ação não duplica intervalos. Uma execução
idêntica já existente é vinculada, e o reenvio do PDF antigo pelo formulário único também registra execução.
Equipe e clima são exigidos, respeitando o clima já registrado para a equipe/data. Topografia anterior, ausência de
sobreposição, tratamento de MND, autoria, conferência por outra pessoa e aprovação Caesb continuam obrigatórios.
Segmentos ambíguos ou recusados ficam na fila da engenharia com o motivo; receber a nota não significa fabricar
intervalos sobre uma pendência. A tela distingue essa fila da verificação do supervisor.

A API nova `/api/ns/execucao` reaproveita o motor existente; `/api/ns/dia` permanece como alias. A antiga API de
`tipo=SERVICO` passa a exigir equipe e registrar execução. Reutilização: `/api/ns/registrar-execucao`.
Engenharia/Administração enviam; Supervisor/RH consultam; perfis de campo não acessam as notas (D-134).
Guia: `docs/NOTAS_DE_SERVICO.md`; testes: `tests/test_ns_unificada.py`.

## 31. Continuidade dos trechos nos dois mapas (05/11/2026)

O responsável mostrou a Programação da Zona 03 com linhas de 160 que não se encontravam, mandou o recorte do CAD com o
160 contínuo e pediu a revisão do mapa inteiro, no Mapa iluminado e na Programação.

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-214 | Trechos que aparecem soltos no mapa | deixar como no HTML / ligar no desenho o que a 06.1 e o arquivo de decisões já ligam | Com uma zona em foco, o tubo que a 06.1 passa para a zona vizinha ou para a Subadutora sumia, e a linha parava no meio da rua. Algumas pontas do mesmo nó ou de um tubo só (JUNTAR) ficavam afastadas. | Ligar no desenho, sem alterar o HTML nem a topologia. | **Correção (05/11/2026):** com uma zona em foco, as outras frentes aparecem cinza, finas e sem toque. Toda parte que termina na ponta do trecho vai para o nó. As pontas JUNTAR se encontram no ponto médio, até 6 m. As emendas entre pranchas se ligam, até 5 m. O desenho curto do NÓ11.1 (Zona 11) é completado em linha reta, porque a parte desenhada mais o que falta dá a extensão da 06.1; continua pendência de desenho. Ficam como estão os cruzamentos e as passagens (de propósito) e as junções J-099 e J-100 (em DÚVIDA). |

Guia: `docs/MAPA_CONTINUIDADE_05-11-2026.md`; `mapa_geral.py` (`completavel`, `_pontas_perto`, `emendar`,
`_calcular`) e `topologia.pontas_juntar`; telas: `htmlFora`, `grupoForaCopia` e `legendaFora` no `iluminado.js`.
Testes: `tests/test_topologia.py` (continuidade) e `tests/test_telas.py`
(`test_zona_em_foco_mostra_as_outras_frentes_em_cinza`).


## 32. Chuva como interferência (05/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-215 | Clima e interferências | marcar Sol diariamente / assumir sem chuva e registrar exceções | Clima obrigatório criava passos sem informação nova. | Interferências e chuva na mesma página. | **Decidido pelo responsável:** sem chuva é o padrão; se chover, entra como interferência com equipe/data/turno/efeito. Sem preenchimento de clima no envio de NS ou apontamento. O padrão é identificado no diário e não cria observação fictícia no banco. Resolver não apaga a chuva ocorrida. Histórico e APIs antigas preservados. Atualiza D-131 para o novo fluxo. |

## 33. Medidas na origem da apropriação (05/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-216 | Memória de cálculo e campos opcionais | somente total e texto obrigatório / parcelas dimensionais e extras opcionais | A MC precisa demonstrar como chegou à quantidade, inclusive perímetro × altura do tapume. | Calcular na origem e transportar a conta ao BM. | **Decidido pelo responsável:** m tem uma medida; m², comprimento/perímetro e largura/altura; m³ acrescenta profundidade. Soma de lados, múltiplas parcelas e repetições; servidor confere o total. Justificativa, descrição complementar, executor, local e anexos não são obrigatórios para apropriar. Aprovação de item, limites contratuais, estorno motivado e medição fechada mantidos. A migração não deduz medidas de totais antigos. |

## 34. Relatório mensal editável (05/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-217 | Formato do RM | PDF / DOCX editável | O responsável quer editar o relatório no Word. | Baixar DOCX pela tela Relatórios. | **Decidido pelo responsável:** RM em Word, com texto/tabelas nativos e figuras inseridas. Mesmos dados e capítulos; teste e pendências continuam identificados. PDF permanece como formato explícito da API. Sem programa de escritório ou dependência nova no servidor. |

Esquema **v26**: coluna `apropriacoes.calculo_json`, executor não informado, clima sem chuva e tabela
`ocorrencia_chuvas`. A migração preserva dados, evidências e referências; não cria chuvas, dimensões ou aprovações.
Guia: `docs/CAMPO_MEMORIA_RM_WORD.md`. A D-214/§31 é reservada ao PR #34 da continuidade dos mapas.

## 35. Revisão da memória dimensional e do RM em Word (06/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-218 | Medidas, MC, atalho da chuva e RM Word | conta como texto / medidas nas colunas e documento nativo completo | A MC precisa permitir conferir o cálculo; o Word precisa abrir em outros leitores e seguir as referências. | Aplicar as decisões do responsável de 06/11/2026. | **Decidido:** lados individuais com nome opcional ou soma, sem misturar os dois na mesma parte; várias partes e repetições, cálculo no servidor. Na MC, uma linha por parte com medidas numéricas e fórmulas; parcela fora da medição explicitada em linha negativa. Item, data e medidas/quantidade continuam sendo os únicos obrigatórios da apropriação. Atalho Choveu registra equipe ou lote das equipes com check-in no dia, incluindo encerrados e sem repetir equipe. RM Word: conteúdo do Lago Sul, visual REV01 e capa anterior com datas brasileiras; cabeçalho rotulado, estilos nativos, sumário por campos, tabelas, croquis e checklists por serviço registrado. Modifica D-216 e D-217. |

`calculo_json` **v2** preserva lados ou soma e dimensões por parte. A versão 1 continua lida, sem deduzir lados de
um total antigo. Não há alteração do esquema v26 nem migração de medidas. Na MC, comprimento × altura para m²;
comprimento × largura × espessura para m³; comprimento × vezes para m. Folhas de trechos com estacas, fotos,
administração local e cadeia MC → vertical → juntada preservadas. Justificativa da folha prevalece; sem ela, usa a
informada na apropriação ou um resumo automático das medidas.

O Word usa namespaces de pacote padrão e a sequência de propriedades OOXML. Datas em dd/mm/aaaa, Arial Narrow,
títulos vinho, tabelas azul-marinho e moldura dupla. Capítulos seguem 1–19; semanas absorvem os dias anteriores à
primeira segunda-feira. Roteiros de `config/rm_checklists.json` só acompanham serviços registrados. Os textos novos
de eletrofusão, reaterro, cadastro e ligações ficam marcados para revisão. Ligações sem data não são atribuídas a
uma semana. Nenhum roteiro constitui verificação, aprovação ou execução adicional. D-56 continua bloqueada.

As tabelas de locação e execução medidas usam lançamentos PROPOSTO do BM; as semanas descrevem a produção física.
Estoque virtual = romaneio − emprestado − retirada líquida; retirada líquida = custódia − sobra devolvida. O efetivo
direto/terceirizado usa a empresa da equipe no check-in; empresa/categoria desconhecida, falta, abono e atestado
continuam PENDENTES. O PDF anterior (`formato=pdf`) permanece no fluxo original. Referências pessoais não são
versionadas. Guia: `CAMPO_MEMORIA_RM_WORD.md`; testes: `test_revisao_pr35.py`.

## 36. Assistente: a IA conversacional (14/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-219 | Quem interpreta e quem grava | a IA grava direto / a IA só interpreta e o código valida, calcula e grava | Uma IA que grava sozinha pode lançar errado e sem autoria clara. | O modelo lê a frase e preenche um rascunho; o código confere com as regras das rotinas e faz a conta; a pessoa confere o formulário e toca; a gravação é pela rota de sempre. | **Decidido pelo responsável:** tela “O que você quer fazer?”; escopo: dúvida de uso, pedido de material, chuva ou interferência e apropriação direta. O assistente não tem rota de gravação. |
| D-220 | Custo da IA | serviço pago / modelo próprio / plano gratuito | Custo zero é obrigatório; o site está na conta gratuita do PythonAnywhere, sem placa de vídeo. | Groq, plano gratuito, modelo `openai/gpt-oss-20b`, chave `GROQ_API_KEY` só no servidor, modelo configurável. | **Decidido pelo responsável.** Sem troca automática para serviço pago: cota esgotada vira aviso na tela, com o texto e o rascunho guardados e o formulário manual disponível. Teto medido: 200 mil tokens por dia (cerca de 140 mensagens), 8 mil por minuto. |
| D-221 | Quem conversa e quem lança | só quem lança conversa / todo login conversa | Dúvida de uso serve a todos; lançamento não. | Todo login conversa. O código confere a permissão em cada função: o modelo nunca decide quem pode. | **Decidido pelo responsável.** Apropriação: `apropriacao`; pedido: `compras_solicitar`; chuva e interferência: `campo`; o encarregado só a equipe e a frente dele. A rota que grava confere de novo. |
| D-222 | Onde fica a conversa | tabela nova no banco / memória do servidor / navegador | Tabela nova é migração de esquema para um piloto; memória se perde ao recarregar o site. | A conversa e o rascunho ficam no navegador, por login; o servidor não guarda estado e confere o rascunho a cada pedido. | **Aplicado, provisório:** sem mudança de esquema (v26). Cada mensagem fica na auditoria (texto, funções chamadas, tokens). Se o piloto vingar, decidir se a conversa passa a ser guardada no banco. |
| D-223 | Como poupar a cota gratuita | toda interação passa pelo modelo / o determinado é aplicado pelo sistema | A cota gratuita é pequena para a obra inteira. | Toque em botão, edição de campo, atalhos e a resposta depois de anotar no rascunho são do código; itens possíveis viram botões agrupados (Instalação × Locação) sem nova chamada. | **Aplicado:** uma chamada por mensagem na maioria dos casos (no máximo 3); freio de 8 mensagens por minuto por login. |
| D-224 | Voz e privacidade | transcrição paga / a do navegador | Custo zero; a mensagem sai do sistema para ser interpretada. | Microfone pela transcrição do próprio navegador, onde existir. Aviso fixo na tela para não escrever dados pessoais; ao modelo vai o perfil, nunca o nome ou o login. | **Aplicado.** O piloto anterior de microfone não está no repositório: nada a reaproveitar. |

Pendências desta entrega: (1) confirmar no console do PythonAnywhere se a conta gratuita alcança `api.groq.com`
(`python3 assistente.py testar`); se não, pedir a inclusão na lista deles, que é gratuita; (2) o modelo gratuito é
pequeno: acerta os casos comuns, mas o rascunho precisa ser conferido antes do toque; (3) acompanhar o consumo pela
auditoria (`/api/assistente/mensagem`) nas primeiras semanas. Guia: `docs/ASSISTENTE_IA.md`; testes:
`tests/test_assistente.py` (modelo simulado) e `ferramentas/assistente/validar_api_real.py` (API real).

## 37. Liberação com planilha de locação (15/11/2026)

**D-225 — Decidida pelo responsável.** A planilha de locação e os croquis formam a NS de topografia. O envio pela
Engenharia ou Administração libera as faixas já identificadas na 06.1. A equipe de engenharia vincula à parte as
faixas sem correspondência segura. A referência na liberação é o nome original da planilha. O sistema usa uma chave
interna baseada nos dados lidos para impedir reenvios duplicados. As notas em PDF continuam registradas pelo fluxo
anterior. O esquema v27 permite a nota com planilha como documento principal e guarda os vínculos com os croquis.

## 38. Assistente: histórico quase zero e conhecimento por seção (15/11/2026)

| ID | Decisão | Opções | Impacto | Recomendação | Provisório / bloqueado |
|---|---|---|---|---|---|
| D-226 | O que vai ao modelo em cada mensagem | a conversa inteira / nada / a mensagem com o rascunho e só a última pergunta pendente | Reenviar a conversa gasta a cota gratuita; sem nada, uma resposta curta (“tapume”) perde o sentido. | Mensagem atual, rascunho, opções da tela e só a última pergunta da IA sem resposta. O conhecimento vem de `docs/CONHECIMENTO_IA.md`, por seção. Funções só as do perfil e da etapa do rascunho; sem chamada extra de classificação. | **Decidido pelo responsável.** A conversa some ao recarregar; o rascunho e o texto digitado ficam. Fonte do conhecimento nesta etapa: o repositório (o Drive fica para lacunas). Valores, prazos, saldos e a situação de um trecho vêm do sistema na hora. Medido com a API real: −22 % de tokens, as mesmas chamadas, 6 de 6 conversas certas (antes 5 de 6). |

Correção feita junto: o guia do PR #39 dizia que o OK interno exige o cadastro de campo; o servidor não exige
(`servicos.ok_fiscalizacao`: execução 100 %, verificação, fotos e nenhum avanço antigo sem posição). O conhecimento
segue o servidor, e um teste confere essa regra. Guia: `docs/ASSISTENTE_IA.md`; conhecimento: `docs/CONHECIMENTO_IA.md`.

## 39. Aceite prévio da Fiscalização (16/11/2026)

**D-229.** Engenharia/Administração enviam as linhas elegíveis do BM após OK interno. O perfil Fiscalização
abre Mapa Iluminado e Fiscalização. Cada linha pode ser aceita, reduzida ou recusada pelo fiscal. Redução,
recusa e reabertura exigem motivo e ficam no histórico. O fiscal pode reabrir uma resposta na medição aberta.
O responsável definiu que, após um aceite parcial, a quantidade aceita permanece no boletim e só o saldo segue
no reenvio. O fechamento congela a quantidade aceita, a administração local proporcional e a relação do que ficou
fora do aceite. O documento oficial continua sendo o BM assinado e protocolado (D-56). Guia em `FISCALIZACAO.md`.

## 40. Soldas aprovadas no BM (16/11/2026)

**D-230 — Complementa a D-31.** Entram as soldas verificadas e aprovadas, pelo tipo e diâmetro do trecho, no
grupo de rede 2.2 confirmado no BM. As combinações sem item compatível ficam com `SOLDA_SEM_ITEM`.
A quantidade estimada por extensão serve ao controle de campo.

## 41. Dados oficiais e regras da medição oficial (17–18/11/2026)

Respostas do responsável pela obra às decisões em aberto, para trocar o banco de teste pelo oficial e preparar a
medição oficial. **Situação** diz se a regra já está no sistema ou ainda falta implementar. A medição continua
de TESTE (`medicao_oficial_liberada = NAO`, D-56) até as regras marcadas "a implementar" entrarem e o ofício à
Caesb ser respondido.

| ID | Decisão original | Decidido | Situação |
|---|---|---|---|
| D-231 | D-01 (controles da importação) | O CTRL-02 foi conferido e aprovado. A aprovação fica em `config/controles.json`, assinada pelo cargo ("Engenharia – responsável pela obra"), em 18/11/2026. O banco oficial começa só com o administrador. Usuários e equipes são recriados à mão. Nenhum lançamento do banco de teste vai para o oficial. | Aplicado |
| D-232 | D-10 e D-11 (perfis) | A matriz de perfis de `config/perfis.json` fica como está. A verificação da execução é feita por outra pessoa que tenha a permissão de verificar. | Aplicado (é a regra atual) |
| D-233 | D-55 (reajuste) | O pacote segue com reajuste R$ 0,00 ("não pedido") até a Ankara protocolar o pedido. | Aplicado (é a regra atual) |
| D-234 | D-59 (conferência da medição) | A conferência interna de 5 itens é obrigatória antes de fechar. Pode ser feita pela mesma pessoa que deu o OK interno. | Aplicado (é a regra atual: o fechamento exige a conferência CONFORME) |
| D-235 | D-16 (corrigir depois do OK interno) | A correção é permitida até a medição fechar. Ela desfaz a proposta do trecho, que volta a ser medida corrigida. | A implementar |
| D-236 | D-30 (medir parte do trecho) | A fiscalização aceita medir parte do trecho no mês (por exemplo, 40 m de um trecho de 100 m). | A implementar |
| D-237 | D-51 (escavação de 1ª categoria × solo mole) | A equipe marca no apontamento o volume em solo mole. Esse volume vai para o 5.4.13 (até 1,5 m) e para o 5.4.14 (1,5 a 3,0 m). O resto vai para o 5.4.11 e o 5.4.15. Acaba o rateio pela proporção do contrato. | A implementar |
| D-238 | D-52 (MND) | Os 4 trechos MND (todos DE 63, 291,26 m) são medidos no 5.16.7, perfuração direcional PEAD 63 (393,52 m no BM). | Aplicado (`config/servicos_rede.json`, chave `mnd`) |
| D-239 | D-53 e D-54 (material da Ankara) | Ferro fundido e aço seguem o 80/10/10 do SL0327 §7.3. Todo o resto, inclusive as conexões PEAD, segue o 80/20: 80 % quando o material chega e a nota é aceita, 20 % quando é aplicado. O tubo da Caesb não é cobrado (só custódia). | A implementar |
| D-240 | Medir quando quiser | Uma aba da medição lista tudo o que já pode ser medido (serviço com OK interno, cadastro aprovado, marcos de material). A pessoa escolhe o que entra no mês ("Adicionar à medição"). Nada entra sozinho, e o que não for escolhido fica para outro mês. O reajuste segue a data em que o serviço foi feito, não a data da medição (contrato 6.1–6.2). | A implementar |
| D-241 | D-58 (cadastro 2.2_5.2.1) | O cadastro do trecho é cobrado quando a Caesb aprova (memorando ESET, trecho verde no mapa). | Aplicado (etapa 6 da esteira) |
| D-242 | D-152 (meses anteriores no BM) | Cada coluna de mês já fechado leva a conta completa daquele mês, não só o valor. | A implementar |
| D-243 | D-153 (memória de cálculo) | Cada trecho começa na estaca 0. | Aplicado (era a provisória) |
| D-244 | D-154 (Juntada impressa) | A Juntada sai com os 347 itens, como o modelo, inclusive os que não foram medidos no mês. | A implementar |
| D-245 | D-155 (período no cabeçalho) | O período vem da conta da Caesb (data da OS e prazo, na aba REAJUSTE do modelo). | A implementar |
| D-246 | D-156 (equipe da folha da ADM) | Os nomes vêm do cadastro de usuários. | Aplicado (era a provisória) |
| D-247 | D-157 (BM diferente do importado) | O pacote é recusado. | Aplicado (era a provisória) |
| D-248 | D-57 (teto por subgrupo) | A pergunta vai no ofício à Caesb. Até a resposta, o desconto do excedente continua só na medição de TESTE, como hipótese listada. | Ofício a redigir |
| D-249 | D-50 (14 serviços sem item) | Ver a tabela abaixo. | Aplicado (`config/servicos_rede.json`; parâmetro `dmt_bota_fora_km`) |
| D-250 | D-50 (recomposição) | Calçada em m² no 5.9.3. Asfalto em m² e espessura: os m² na imprimação (5.9.2) e na pintura de ligação (5.9.4), e m² × espessura no concreto asfáltico (5.9.5, m³). Cada item só até a quantidade do contrato; o excedente fica PENDENTE e vai no ofício pedindo aumento. Decidido em 01/12/2026. | Aplicado (`config/servicos_rede.json`, chave `recomposicao`) |

**D-249: serviços da aba REDE da 06.1 sem item comprovado.** As quantidades sugeridas vêm das fórmulas da 06.1
REV01 (aba REDE, proporcionais ao comprimento do trecho). Na medição vale o que a equipe confirma no apontamento.
"Até o limite" quer dizer até a quantidade do item no BM. O excedente fica PENDENTE e vai no ofício pedindo
aumento de quantidade.

| Serviço (coluna da 06.1) | Item do BM | Regra |
|---|---|---|
| LASTRO (AQ) | 2.2_5.5.4 | Todo o volume. |
| ATERRO AREIA (AR) | 2.2_5.4.1 e 2.2_5.4.2 | A parte até 1,5 m vai para o 5.4.1 e a de 1,5 a 3,0 m vai para o 5.4.2, na mesma divisão da escavação do trecho. |
| REATERRO (AS) | 2.2_5.4.21 e 2.2_5.4.20 | A parte até 1,5 m vai para o 5.4.21 e a de 1,5 a 3,0 m vai para o 5.4.20, na mesma divisão da escavação do trecho. |
| ESC. PONTALETE ≥1,25 <1,5 (BD) e ESC. DESCONTÍNUO ≥1,5 <3,0 (BE) | 2.2_5.5.3 | As duas colunas no mesmo item (é o único escoramento de Redes). |
| CARGA (BB) | 2.2_5.4.7 e 2.2_5.14.1 | O mesmo volume entra nos dois itens: a carga no caminhão (5.4.7) e o espalhamento no bota-fora (5.14.1), que nenhuma coluna media. |
| CARGA DE ROCHA (BC) | 2.2_5.4.7 | Junto com a terra, no mesmo caminhão e no mesmo destino. |
| TRANSPORTE A GRANEL (BG) | 2.2_5.4.23 e 2.2_5.4.22 | Volume carregado (carga + carga de rocha) × distância fixa até o bota-fora, a URE do SLU na Estrutural: **44,85 km**, a mesma do orçamento (o 5.4.23 tem 2.499.615,82 m³×km = 83.320,53 m³ × 30 km, e o 5.4.22 tem 1.237.201,90 m³×km = 83.320,53 m³ × 14,85 km). Por m³: 30 km vão para o 5.4.23 e 14,85 km vão para o 5.4.22. A distância fica num parâmetro que a engenharia pode mudar se o bota-fora mudar. A 06.1 usou a distância até o canteiro (coluna AK = AA), que não vale para a medição. |
| TAPUME DESC. MÓVEL (AO) | 2.2_5.3.2 | Tela laranja, até o limite (26.777,09 m²); o excedente vai no ofício. |
| PLACA SINALIZAÇÃO (BH) | 2.2_5.14.6 | Até o limite (8 m²); o excedente vai no ofício. |
| FURO SOND. (AN), SINALIZAÇÃO NOTURNA (BI), PASSADIÇO – CHAPA DE AÇO (BJ), PASSADIÇO – TÁBUAS (BK) | — | Sem item no contrato. Ficam PENDENTES e vão no ofício pedindo preço extracontratual. |

## 42. Dados reais no banco oficial: a carga, as ordens de compra e as medições da Caesb (01/12/2026)

O responsável pediu que o site já mostre a NS de topografia, os pedidos de material comprados e o trabalho da 1ª e da
2ª medição. O banco oficial está no ar desde a troca da §41. O repositório é público, então os dados reais vão num
pacote privado, fora do Git, aplicado pelo console (`carga_obra.py`, passo a passo em `docs/NUVEM.md` §3).

| ID | Decisão | Decidido | Situação |
|---|---|---|---|
| D-251 | Como os dados reais entram no banco oficial e como fica a ordem de compra | Pelo pacote privado (`carga.json` e os arquivos que ele cita), com o site parado: simula primeiro, grava com `--aplicar` depois do backup verificado; cada passo usa a regra do site com o login informado como autor; rodar de novo não duplica. A NS de topografia entra pela planilha de locação (D-225); as faixas que o site não liga sozinho são ligadas pelas linhas da 06.1 do trecho físico, nunca pelo id calculado do trecho físico, e passam pelos mesmos limites da tela (5 %). A ordem de compra vira a requisição da obra toda com o pedido de compra emitido (fornecedor, data, prazo e preço). Com a ordem de compra e sem nota fiscal, a requisição fica **aguardando a entrega**; a nota ligada depois segue a regra da D-196. Linha da ordem sem material inequívoco do catálogo fica "a identificar". | Aplicado (`carga_obra.py`, `solicitacoes.listar`, `web/solicitacoes.js`) |
| D-252 | A 1ª e a 2ª medição, feitas pela Caesb fora do sistema | A 1ª está aprovada; a 2ª foi executada e espera a aprovação (provisória). Entram item a item do BM da medição, com a quantidade e o valor do BM (sem BDI e sem o K), e aparecem na Medição como "Medições da Caesb". Ficam à parte da medição de TESTE (D-56) e não entram nela; `medicoes_caesb.medido_por_item` diz o que cada item já teve medido. A carga atualiza a provisória e nunca muda a aprovada. As tabelas são criadas pela própria carga, sem mudar a versão do esquema. | Aplicado (`medicoes_caesb.py`, `/api/medicoes-caesb`) |
| D-253 | O executado dos diários de obra | O que diz o que foi executado são a nota de serviço e o diário de obra. A estaca do diário é convertida no trecho da 06.1 pela NS de topografia da rede: a estaca 0 fica no nó em que ela começa e cresce no sentido dela. O site só aceita assentamento em trecho liberado pela topografia. | Aplicado (`carga_obra.carregar_execucao`): cada dia do diário vira a escavação (etapa complementar) e o assentamento (apontamento informado, "Diário de obra da Caesb de dd/mm/aaaa" no lugar da NS do dia), no intervalo do trecho da 06.1. O assentamento exige a equipe cadastrada com integrantes; sem ela, entra só a escavação e a carga avisa. Na Subadutora Rede 1 DN 500, a estaca 0+00 da NS é o NÓ39.2 da PB23 (296 m da NS até o NÓ39.1, 293,89 m no TR004): os diários de 18 a 27/11 dão 0 a 160 m do TR004. |
| D-254 | NS de topografia sem croqui e planilha sem o total de folhas | O responsável mandou só a planilha da Rede 1, sem croqui, e pediu o mapa pintado. A carga do console aceita a planilha de locação sem croqui, com o aviso "croqui da topografia pendente"; o envio pela tela continua exigindo o croqui (D-225). A folha escrita "No. Folha: 01", sem o total, vale com o total igual ao número de abas da planilha, com aviso para conferir se nenhuma folha ficou de fora; "REDE 01" e "REDE 1" são a mesma rede. Na Rede 1, os últimos 11 m (VRP 04 → NÓ 99) não batem com a 06.1 (3,7 m da VRP-04 ao NÓ99.1) e ficam para a engenharia ligar na tela. | Aplicado (`ns_locacao.enviar(sem_croqui=True)`, `ns_leitura.ler_locacao`) |
