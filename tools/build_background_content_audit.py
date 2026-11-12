"""Renderiza o snapshot auditado; não infere pareceres nem modifica arte/runtime."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'docs/arte/auditoria-conteudo-fundos-2026-11-12'
DATA = json.loads((BASE / 'inventario.json').read_text(encoding='utf-8'))
OUT = ROOT / 'docs/catalogo/fundos-conteudo-auditoria.html'


def esc(value):
    return html.escape(str(value), quote=True)


def link(path, label=None):
    return f'<a href="../../{esc(path)}">{esc(label or path)}</a>'


def evidence(name, label=None):
    return link('docs/arte/auditoria-conteudo-fundos-2026-11-12/' + name, label or name)


def main():
    rows = {x['id']: x for x in DATA['backgrounds']}
    counts = DATA['coverage']
    parts = ['''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Todos os fundos — auditoria de conteúdo</title>
<link rel="stylesheet" href="cenarios-direcao-arte.css">
<style>.audit-wrap{max-width:1450px;margin:auto;padding:32px 4vw}.audit-family{border-top:2px solid #a5b8c1;padding-top:24px;margin-top:36px}.variants{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}.variant{background:white;border:1px solid #ccd6d8;padding:14px;min-width:0}.variant img{width:100%;height:auto}.variant code,.variant a,td{overflow-wrap:anywhere}.audit-wrap table{width:100%}.audit-wrap th,.audit-wrap td{vertical-align:top}details{margin:12px 0}summary{cursor:pointer}.audit-wrap input{padding:12px;max-width:100%;width:550px}.note{background:#fff4d8;padding:18px;border-left:4px solid #a86424}</style></head><body><main class="audit-wrap">
<p><a href="cenarios-direcao-arte.html">← Catálogo principal e entregas</a> · <a href="integral.html">Atlas integral</a></p>
<h1>Todos os fundos: objetos, uso e presença</h1>
<p>Geometria, cores e iluminação aprovadas permanecem preservadas. Esta auditoria avalia equipamentos, decoração, objetos e sinais de uso, público e atendentes. Não gera arte nem muda runtime.</p>''']
    parts.append(f'<p class="status-note"><strong>{counts["visual_snapshot"]}/{counts["background_candidates"]} imagens do snapshot inspecionadas em {counts["families"]} famílias.</strong> Universo de {counts["all_image_files"]} imagens enumerado: {counts["background_candidates"]} candidatos a fundo, incluindo sete legados e uma tela gráfica; as outras {counts["all_image_files"] - counts["background_candidates"]} estão listadas por exclusão explícita. São 27 pares de originais inspecionados, 12 pranchas iniciais, uma suplementar de sete imagens, três de originais e três reinspeções individuais após alteração concorrente. Complementos posteriores: quatro bases ateliê/Pontes reinspecionadas e seis variantes ocupadas de refeitórios comparadas às bases vazias; lote Pontes/feira com seis caminhos e cinco imagens únicas (duas revisões e quatro novos caminhos); evidências próprias nas fichas.</p>')
    parts.append('<p class="note">Inspecionado não significa aprovado. O parecer cobre o conteúdo visível nas pranchas; texto miúdo, contatos, reflexos dinâmicos e oclusão exigem teste no motor. Os hashes identificam a versão observada. Uma mudança posterior reabre a revisão; o checkout não está congelado. As capturas/pranchas são evidência documental, não nova arte.</p>')
    parts.append('<section id="fechamento-final-12nov" class="status-note" style="margin:24px auto;max-width:92%;padding:20px;overflow-wrap:anywhere"><h2>Estado vigente — fechamento localizado</h2><p><strong>164 fundos / 67 famílias; 33 propostas extras originais.</strong> Pauta Polo, material da aula, apoio de entrevista Saúde, exposição Aterro e almoço exclusivo Casarão integrados; Pontes mantido por evidência dos materiais existentes. <a href="../arte/producao-cenarios-2026-11-12/qa-seis-pontos-espaciais.md">18 casos/42 asserções, repetição final almoço 2/6, lint17h30 e 26 capturas</a>. As copas internas têm louça e escorredor; st_10 usa a variante de almoço e corte posterior que deixa a farofa fora do quadro.</p><p><a href="../arte/producao-cenarios-2026-11-12/revisao-final-audio-cenarios.md">Revisão independente de áudio: P1 técnicos fechados, acervo preservado</a>. Não equivale a audição artística, campanha inteira ou web. Cobertura visual diurna e localizada; imagens estáticas e ocultação parcial pelo HUD continuam discriminadas. Nenhuma CG precisa ser refeita por estas seis mudanças.</p><p><a href="cenarios-direcao-arte.html#acompanhamento">Galeria completa com antes/depois e proveniência</a> · <a href="fundos-conteudo-auditoria.html">Auditoria de todos os fundos</a> · <a href="../arte/producao-cenarios-2026-11-12/matriz-67-familias-atual.md">Matriz reconciliada</a>. Uma etapa coordenadora em andamento: consolidar e realizar commit na main. Registros anteriores abaixo são históricos, não filas atuais.</p></section>')
    parts.append('')
    parts.append('<section id="criterios"><h2>Identidade e atendimento — critérios ampliados</h2>')
    for value in DATA.get('content_criteria', {}).values():
        parts.append('<p>'+esc(value)+'</p>')
    changes = DATA.get('criteria_revision', {}).get('changed_since_visual_snapshot', [])
    parts.append('<p class="note">'+str(len(changes))+' arquivos mudaram desde a inspeção visual. Os hashes e pareceres históricos permanecem preservados; esta revisão de critérios não aprova conteúdo novo nem presença no motor.</p>')
    for change in changes:
        parts.append('<p>'+link(change['path'])+' · hash atual conferido: <code>'+esc(change['current_sha256'])+'</code> · reinspeção pendente.</p>')
    pending = counts.get('new_files_after_snapshot', [])
    parts.append('<p>'+str(len(pending))+' arquivos novos fora deste snapshot acumulado, ainda sem parecer visual nesta auditoria.</p>')
    for path in pending:
        parts.append('<p>'+link(path)+' — classificação/revisão pendente.</p>')
    parts.append('</section>')
    parts.append('<p>Atualização: seis gestos e retrato Celina estão classificados fora de fundos; dois letreiros URBANO e quatro bases laboratório/Farol foram reinspecionados. Integração e QA localizado reconciliados nas janelas posteriores; histórico desta entrega preservado. '+link('docs/arte/producao-cenarios-2026-11-12/celina-transito-entrega.md','Entrega Celina/trânsito')+' · '+link('docs/arte/producao-cenarios-2026-11-12/vida-laboratorio-farol.md','Entrega laboratório/Farol')+'</p>')
    parts.append('<p class="note">Cozinhas/cafés: 16 substituições estáveis reinspecionadas, incluindo as 12 divergências anteriores; não são novos fundos nem aceite motor. J2/J2noite entregues e aprovadas no QA localizado vida12 (4 casos/12 asserções). '+link('docs/arte/producao-cenarios-2026-11-12/matriz-estados-cozinhas-cafes.json','Matriz de estados do lote')+'</p>')
    parts.append('<p class="note">QA parcial vida9–11 confirmado, sem campanha inteira/web/audição artística. S4 revalidada no hash final; J2/J2noite aprovadas vida12; mostra coberta vida14 (41/99), sem campanha inteira/web/audição artística. '+link('docs/arte/producao-cenarios-2026-11-12/reconciliacao-qa-vida9-11.json','Escopo, resultados e hashes')+'</p>')
    parts.append('<p>'+link('docs/arte/producao-cenarios-2026-11-12/matriz-67-familias-atual.md','Matriz atual das 67 famílias e 33 extras originais')+' · '+link('docs/arte/producao-cenarios-2026-11-12/reconciliacao-qa-vida12.json','QA J2 vida12')+'</p>')
    parts.append('<p>' + evidence('inventario.json', 'Inventário completo, hashes, registros e consumidores') + ' · ' + evidence('relatorio.md', 'Relatório, cobertura e limites') + '</p>')
    parts.append('''<nav><a href="#familias">Famílias e variantes</a> · <a href="#registros">Registros/dinâmicos</a> · <a href="#universo">Todos os arquivos/exclusões</a></nav>
<h2>Prioridades de conteúdo</h2><ul>
<li>Cafés públicos: vitrines, utensílios e atendimento; refectórios: serviço/alimentos e público por turno.</li>
<li>Escritórios: pessoas trabalhando e telas da etapa, preservando versões vazias; noite não implica sempre expediente.</li>
<li>Ateliê: máquina, linhas, tesoura e moldes já aparecem na reinspeção diurna; validar continuidade noturna e hotspots.</li>
<li>Pontes: desenhos expostos e trabalho coletivo, sem antecipar o caderno concluído do jogador.</li>
<li>Camadas já existentes: não duplicar NPCs, pratos, panela, bilhete, carretel, gato, notebook ou recepcionista.</li></ul>
<p>Responsáveis históricos: cozinhas ctx_5f233e1f0587; telas/trânsito ctx_9a56a628d0ef; público/festa/cinema ctx_c50e343fe49c. Entregas e QA posteriores estão reconciliados na matriz atual; estes IDs não indicam produção ainda ativa. Extras residuais dependem da decisão explícita da coordenação.</p>
<label for="audit-search">Filtrar família, arquivo ou observação</label><br><input id="audit-search" type="search" placeholder="Ex.: ateliê, café, legado, público">
<p id="filter-count" aria-live="polite"></p><section id="familias">''')
    for family in DATA['families']:
        parts.append(f'<article class="audit-family"><h2>{esc(family["title"])}</h2><p><strong>{esc(family["priority"])} · {esc(family["decision"])}</strong></p>')
        for field, title in [('observed','Observado visualmente'),('comparison','Comparação com originais'),('proposal','Manter/corrigir'),('public','Público plausível'),('risk','Risco de duplicação ou oclusão'),('identity_proposal','Decoração extra e identidade — proposta'),('service_requirement','Atendimento condicionado ao funcionamento'),('proposal_status','Estado desta proposta')]:
            parts.append(f'<p><strong>{title}:</strong> {esc(family[field])}</p>')
        if family.get('closure_current'):
            parts.append('<p class="note"><strong>Reconciliação atual:</strong> '+esc(family['closure_current']['finding'])+'</p>')
        if family.get('runtime_review'):
            parts.append('<p class="note">'+esc(family['runtime_review'])+'</p>')
        parts.append('<div class="variants">')
        for ident in family['ids']:
            row = rows[ident]
            parts.append(f'<section class="variant" id="bg-{ident}"><h3>{ident:03} · {esc(row["variant_label"])}</h3><a href="../../{esc(row["path"])}"><img loading="lazy" src="../../{esc(row["path"])}" alt="{esc(row["variant_label"])} — arquivo atual"></a>')
            parts.append('<p>'+link(row['path'])+'</p><p>'+esc(row['status'])+'</p><p><strong>Horário/estado:</strong> '+esc(row['time_note'])+'</p>')
            parts.append('<p><strong>Versão inspecionada:</strong> <code>'+esc(row['snapshot_sha256'])+'</code></p>')
            parts.append('<p>'+evidence(row['sheet'],'Prancha observada')+'</p>')
            if row.get('variant_note'):
                parts.append('<p class="note">'+esc(row['variant_note'])+' '+evidence(row['reinspection_sheet'],'Reinspeção')+'</p>')
            if row.get('original'):
                parts.append('<p>'+link(row['original'],'Original preservado inspecionado')+'</p>')
            parts.append('<details><summary>Registros e consumidores ('+str(len(row['consumers']))+' ocorrências)</summary>')
            if row.get('dynamic_evidence'):
                parts.append('<p>Seleção dinâmica: '+' · '.join(link(x) for x in row['dynamic_evidence'])+'</p>')
            for use in row['consumers'][:12]:
                parts.append('<p>'+link(use['path'],use['path']+':'+str(use['line']))+'<br><code>'+esc(use['text'])+'</code></p>')
            parts.append('<p>Ocorrências completas no JSON. Declaração ou busca por identificador não prova alcançabilidade; aliases homônimos do legado não comprovam consumo do PNG antigo.</p></details></section>')
        parts.append('</div></article>')
    parts.append('</section><section id="registros"><h2>Registros e caminhos dinâmicos</h2><details><summary>'+str(len(DATA['background_records']))+' linhas de declaração/construção de fundos</summary>')
    for row in DATA['background_records']:
        parts.append('<p>'+link(row['path'],row['path']+':'+str(row['line']))+' <code>'+esc(row['text'])+'</code></p>')
    parts.append('</details><p>Variantes por matriz de cor são registros, não PNGs adicionais. Foram enumeradas; esta rodada preserva luz aprovada e não propõe recoloração. Seletores construídos por código estão destacados nas fichas, sem classificá-los como arquivos ausentes.</p></section>')
    parts.append('<section id="universo"><h2>Universo enumerado: nenhuma exclusão silenciosa</h2><details><summary>'+str(len(DATA['all']))+' arquivos e categorias</summary><table><thead><tr><th>Arquivo</th><th>Classificação</th><th>Motivo</th></tr></thead><tbody>')
    for row in DATA['all']:
        parts.append('<tr><td>'+link(row['path'])+'</td><td>'+esc(row['category'])+'</td><td>'+esc(row['reason'])+'</td></tr>')
    parts.append('''</tbody></table></details><p>CGs, filmes/quadros projetados, sprites, ícones do mapa, objetos, artefatos e UI não são cenários físicos desta auditoria. Permanecem enumerados; as CGs continuam no <a href="cenarios-direcao-arte.html#cgs-atual">acompanhamento próprio</a>. Arquivos originais em docs são evidência, não fundos runtime adicionais.</p></section></main>
<script>const search=document.getElementById('audit-search');const cards=[...document.querySelectorAll('.audit-family')];function filter(){const q=search.value.toLocaleLowerCase('pt-BR');let count=0;cards.forEach(card=>{card.hidden=!card.textContent.toLocaleLowerCase('pt-BR').includes(q);if(!card.hidden)count++});document.getElementById('filter-count').textContent=count+' de '+cards.length+' famílias exibidas; cobertura de inspeção não muda com o filtro.'}search.addEventListener('input',filter);filter();</script></body></html>''')
    OUT.write_text('\n'.join(parts), encoding='utf-8')
    print(f'{OUT.name}: {len(rows)} fichas, {len(DATA["families"])} famílias, {len(DATA["all"])} arquivos')


if __name__ == '__main__':
    main()
