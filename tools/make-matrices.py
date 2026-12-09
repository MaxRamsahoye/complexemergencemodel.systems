# Writes matrices/index.html: the Matrices page - three tables drawn from
# the article (its sections 3-4, 5 and 6-7), with a preview card for each.
# Run from the repository root: python3 tools/make-matrices.py
import re
HEAD = open('overviews/index.html').read()
head = HEAD[:HEAD.index('<style>')]
head = head.replace('Each section of The Complex Emergence Model in brief.', 'Three matrices drawn from The Complex Emergence Model: its genealogy of models, its structural reductionisms and its generative dynamics.')
head = head.replace('Overviews — Complex Emergence', 'Matrices — Complex Emergence').replace('/overviews/', '/matrices/')

M = []
M.append(dict(
  id='model-genealogy', kicker='Matrix 1 · See Article Sections 3–4', secs=['precursors', 'emergence-model'], title='Model Genealogy',
  desc='The models of civilisation as interacting structures, from Marx to the Complex Emergence Model: their structures, where each places causal primacy, and their limits.',
  read='../#precursors',
  cols=['Model', 'Theorist', 'Structures', 'Causal primacy', 'Organising principle', 'Limits'],
  rows=[
    ['Classical Marxism: Base-Superstructure', 'Karl Marx; elaborated by Gramsci and Althusser',
     '<b>2</b> &ndash; Base (economy: the modes, forces and relations of production); Superstructure (law, politics, ideology, culture, art)',
     'The base: <em>economic determinism</em>', 'Two layers, the superstructure rising on the base',
     'Classical Marxism attended mainly to the base; post-Marxists (&lsquo;cultural hegemony&rsquo;, &lsquo;ideological apparatuses&rsquo;) had to elaborate the superstructure'],
    ['Cultural Materialism: Infrastructure-Structure-Superstructure', 'Marvin Harris',
     '<b>3</b> &ndash; Infrastructure (technology); Structure (political economy); Superstructure (cultural psychology)',
     'The infrastructure: <em>infrastructural determinism</em>', 'Three layers: infrastructure added beneath structure (previously base)',
     'Primacy still attributed to a single structure'],
    ['Integral Model: Four Quadrants', 'Ken Wilber',
     '<b>4</b> quadrants &ndash; Interior-Individual, Exterior-Individual, Interior-Collective, Exterior-Collective',
     'None: the quadrants arise together', 'Two axes: interior vs. exterior, individual vs. collective',
     'A metatheory of all dimensions of reality, not a model of civilisational structures'],
    ['The Emergence Model', 'Daniel Schmachtenberger (2017)',
     '<b>4</b> &ndash; Superstructure; Physiologic structure; Social structure; Infrastructure',
     'None: each &lsquo;equally fundamental, irreducible to the others&rsquo;', 'Cultural materialism set in the four quadrants, adding the physiologic structure (bodies and brains)',
     'Culture and biology assigned to the interior, though both exist at population level; the quadrants do not neatly map onto the structures'],
    ['The Complex Emergence Model', 'This article',
     '<b>11</b> &ndash; Micro-, meso-, macro-, meta-, infra-, inter-, super-, sub-, bio-, eco- and cosmostructure',
     'None: problems co-produced across every structure and scale of human agency', 'A stack of structures, with system dynamics (metastructure) and developmental process (macrostructure) running through all',
     '&mdash;'],
  ]))
M.append(dict(
  id='structural-reductionisms', kicker='Matrix 2 · See Article Section 5', secs=['structural-primacy'], title='Structural Reductionisms',
  desc='The recurring tendency to reduce civilisation to a single structure: for each reductionism, the structure it privileges, its determinism, its problematisation and its solutionism.',
  read='../#structural-primacy',
  cols=['Reductionism', 'Structure', 'Determinism', 'Problematisation', 'Solutionism', 'Exemplars'],
  rows=[
    ['Culturalism', 'Superstructure', 'History is the unfolding of &lsquo;mind&rsquo;; institutions crystallise what a society believes and values', 'Mistaken models of self and world, giving rise to disenchantment and nihilism', 'A new grand narrative &ndash; a cultural paradigm-shift &ndash; that economy and technology will follow', 'Hegel&rsquo;s <em>Geist</em>'],
    ['Economism', 'Structure (interstructure)', 'Political economy is the base; ideology, psychology and culture emerge from it', 'Inequality, ecological crisis and existential risk as &lsquo;capitalogenic&rsquo;: the life-blind logic of capital', 'A new political economy, beyond money, markets, states and corporations', 'Marxist materialism'],
    ['Technologism', 'Infrastructure', 'Technology constrains economics, and economics constrains culture', 'The industrial-technological system as the root of unfreedom and ecological peril', 'The next technology as the mechanism that remakes the world in its image', 'Ellul, Kaczynski, the primitivists; the Futurists, techno-optimists'],
    ['Naturalisation', 'Biostructure, substructure, ecostructure', 'Evolved human nature, geography and Darwinian selection fix the range of possible societies', 'The mismatch thesis: &lsquo;Palaeolithic emotions, medieval institutions and god-like technology&rsquo;; ecological overshoot', 'Institutions designed around our biases; living within ecological limits; re-engineering human nature', 'Sociobiology, evolutionary psychology, Jared Diamond, E. O. Wilson'],
    ['Physicalisation', 'Cosmostructure', 'Civilisation as a thermodynamic phenomenon, advancing with the energy it harnesses', 'For accelerationists, whatever impedes the cosmic gradient; for ecological economists, the entropy law itself', 'Accelerate and climb the Kardashev scale, or return within thermodynamic limits', 'Leslie White, Kardashev, e/acc, Georgescu-Roegen'],
    ['Individualisation', 'Microstructure', 'The Great Man theory: individuals bend events to their will', 'Villainisation: particular bad actors whose removal would set things right', 'Heroism: the right leader or founder; or every individual&rsquo;s choices', 'Carlyle; the personal carbon footprint'],
    ['Collectivisation', 'Mesostructure', 'Groups, not persons or impersonal structures, steer history', 'A power elite steering civilisation in its own interest; or &lsquo;humanity as a whole&rsquo;', 'Expose, regulate, displace or overthrow the elite; or collectively change course', 'C. Wright Mills, Eisenhower; Anthropocene discourse'],
    ['Historicisation', 'Macrostructure', 'The historical process itself has a shape and logic no participant intends', 'A phase in a process: the late stage of a cycle, an overshoot of complexity, a destructive selection pressure', 'Read the process correctly: prepare for the coming phase, steer the transition, design the variants selection will favour', 'Ibn Khaldun, Spengler, Toynbee, Turchin, Tilly, Henrich'],
    ['Neoidealism', 'Superstructure (cultural paradigm)', 'The metacrisis is a crisis of consciousness: of meaning, perception or developmental stage', 'A reductive, atomised, instrumentalist paradigm generating the crises downstream', 'Inner development: wisdom, sense-making, higher stages of consciousness', 'Vervaeke, McGilchrist, integral and metamodern traditions, Inner Development Goals'],
    ['Neorealism', 'Metastructure (evolutionary game theory)', 'Competitive selection dynamics across structures; institutions, technologies and cultures as their epiphenomena', 'Multipolar traps, arms races and tragedies of the commons', 'New coordination mechanisms and game designs that change the payoffs, not the players', 'Thucydides, Hobbes, Machiavelli, Malthus; Schmachtenberger&rsquo;s generator functions, Alexander&rsquo;s &lsquo;Moloch&rsquo;'],
  ]))
M.append(dict(
  id='generative-dynamics', kicker='Matrix 3 · See Article Sections 6 &amp; 8', secs=['complex-emergence-model', 'generative-dynamics'], title='Generative Dynamics Decomposed',
  desc='Schmachtenberger&rsquo;s generator functions read through the Complex Emergence Model: how each is co-produced across the structures and scales of human agency.',
  read='../#generative-dynamics',
  cols=['Structure', 'The Multi-Polar Trap', 'Exponential Technological Acceleration', 'Narrow-Boundary Problem-Solving'],
  lead=['Scales of agency and civilisational structures', 'Competing actors each do what, if all do it, leaves all worse off &ndash; and none can refrain alone', 'Technological power grows exponentially, outpacing the wisdom and governance to wield it', 'Problems solved in narrow, isolated ways, pushing harm elsewhere and creating new problems'],
  rows=[
    ['Microstructure <span>Individual Agency</span>', 'Individually reasonable choices: &lsquo;if I don&rsquo;t, someone else will&rsquo;; responsibility diffused', 'Unprecedented leverage: a researcher, hacker or small team now wields capacities once reserved for states', 'Specialists rewarded for narrow objectives, rarely placed to see second-order effects'],
    ['Mesostructure <span>Collective Agency</span>', 'Firms and states as the principal players &ndash; yet coalitions, treaties and standards can escape the trap', 'Labs, firms and defence establishments favour speed over safety; regulators lag behind', 'Organisations siloed by design, solving their problem by exporting its costs'],
    ['Macrostructure <span>Historical Process</span>', 'A selection process: cooperators are outcompeted, ratcheting rivalry into institutions', 'Acceleration as history&rsquo;s long-run signature; the gap with institutional change widening', 'Layered fixes accumulate into complexity, with diminishing returns (Tainter)'],
    ['Infrastructure <span>Tech Stack</span>', 'Raises the stakes and speed of rivalry &ndash; but verification and transparency tools can enforce cooperation', 'Compounding compute, near-free replication and AI accelerating research itself', 'Technologies built for specified functions, their side effects outside the brief; tech fixing tech'],
    ['Interstructure <span>Political Economy</span>', 'Markets, sovereign states and growth imperatives write the payoff matrix; unpriced externalities make defection cheap', 'Capital, intellectual property and state investment reward acceleration; regulation slow and captured', 'Markets price only what is traded; single metrics &ndash; GDP, shareholder value &ndash; institutionalise the isolated view'],
    ['Superstructure <span>Cultural Psychology</span>', 'Defines what counts as winning and supplies us-and-them narratives &ndash; or shared norms that underwrite cooperation (Ostrom)', 'Narratives of progress and disruption legitimise speed; sense-making lags', 'The analytic paradigm of modernity: problems broken into parts, each to an expert'],
    ['Substructure <span>Evolutionary Psychology</span>', 'Status competition, in-group loyalty, short-term discounting &ndash; alongside reciprocity and norm enforcement', 'Evolved for local, linear worlds: we intuit exponential growth and distant risks poorly', 'Cognition tuned to immediate, local threats; a preference for simple causes and single culprits'],
  ],
  figure=('<div class="mx-dg">'
          '<div class="mx-dg-tabs" role="group" aria-label="Generators"></div>'
          '<div class="mx-dg-figure"></div>'
          '<p class="mx-dg-hint">Choose a generator, then select any combination of scales of agency and structures to read across the matrix below, or the generator for all of them.</p>'
          '</div>'),
  more='These generator functions belong to the metastructure and macrostructure: not located in any one structure, but recurring system dynamics that emerge from and operate through all of them. See <a href="https://maxramsahoye.github.io/themetacrisis.global/decomposed/" target="_blank" rel="noopener">Generative Dynamics Decomposed</a> at <a href="https://maxramsahoye.github.io/themetacrisis.global/" target="_blank" rel="noopener"><em>The Metacrisis as Problem Complex, Generative Dynamics &amp; Attractor States</em></a> for a breakdown of a larger set of 20+ generators, including the 3 displayed here.'))

def thumb(i):
    # a small matrix: a header row and column in violet, cells in tints
    rows, cols = [(6, 6), (8, 6), (8, 4)][i]
    W, H, x0, y0 = 220, 140, 40, 20
    cw, ch = W / cols, H / rows
    out = ''
    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0: f = 'var(--h0)'
            elif r == 0 or c == 0: f = 'var(--h1)'
            else: f = 'var(--h2)' if (r + c) % 2 else 'var(--h3)'
            out += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x0 + c * cw + 1.5, y0 + r * ch + 1.5, cw - 3, ch - 3, f)
    return '<svg class="mx-thumb" viewBox="0 0 300 180" aria-hidden="true">' + out + '</svg>'

cards = ''
views = ''
for i, m in enumerate(M):
    cards += '<a class="mx-card" href="#%s">%s<p class="mx-kicker" data-secs="%s">%s</p><h2 class="mx-title">%s</h2><p class="mx-desc">%s</p></a>' % (m['id'], thumb(i), ' '.join(m['secs']), m['kicker'], m['title'], m['desc'])
    t = '<table class="mx-table"><thead><tr>' + ''.join('<th scope="col">%s</th>' % c for c in m['cols']) + '</tr>'
    if m.get('lead'):
        t += '<tr class="mx-lead">' + ''.join('<td>%s</td>' % c for c in m['lead']) + '</tr>'
    t += '</thead><tbody>'
    for r in m['rows']:
        t += '<tr><th scope="row">%s</th>%s</tr>' % (r[0], ''.join('<td>%s</td>' % c for c in r[1:]))
    t += '</tbody></table>'
    views += ('<section class="mx-view" id="%s" hidden><p class="mx-kicker mx-view-kicker" data-secs="%s">%s</p><h1 class="page-title mx-view-title">%s</h1><p class="mx-view-desc">%s</p>%s'
              '<div class="mx-scroll">%s</div>%s<p class="mx-read"><a href="%s">Read the section</a></p></section>') % (
              m['id'], ' '.join(m['secs']), m['kicker'], m['title'], m['desc'] + ((' ' + m['more']) if m.get('more') else ''), m.get('figure', ''), t, ('<p class="mx-note">%s</p>' % m['note']) if m.get('note') else '', m['read'])

STYLE = '''<style>
    /* no band at the top and no footer, as on the Models page: the corner
       controls and the top menu in the page's own colours */
    .site-footer {
      display: none;
    }

    html:not([data-theme]) body.no-band :is(.back-arrow, .theme-toggle, .top-nav, .over-band) {
      --canvas-ink: #000000;
      --muted: #8c8c8c;
      --link-blue: #1a3a9c;
    }

    /* the site name in the top-right corner, as on the Overviews */
    .site-title,
    body.footer-in-view .site-title {
      position: absolute;
      z-index: 10;
      top: 32px;
      right: 40px;
      left: auto;
      bottom: auto;
      margin: 0;
      text-align: right;
      opacity: 1;
      pointer-events: auto;
    }

    @media (max-width: 960px) {
      .site-title,
      body.footer-in-view .site-title {
        top: 26px;
        right: 24px;
      }
    }

    @media (max-width: 600px) {
      .site-title,
      body.footer-in-view .site-title {
        top: 22px;
      }
    }

    /* the cards, as the Models page has them */
    .mx-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 32px;
      margin-top: 72px;
    }

    .mx-card {
      display: flex;
      flex-direction: column;
      padding: 26px 26px 28px;
      border: 1.5px solid color-mix(in srgb, currentColor 28%, transparent);
      color: inherit;
      text-decoration: none;
      transition: background-color 0.2s ease, border-color 0.2s ease;
    }

    .mx-card:hover,
    .mx-card:focus-visible {
      border-color: var(--link-blue);
      background: color-mix(in srgb, var(--link-blue) 8%, transparent);
      outline: none;
    }

    .mx-thumb {
      display: block;
      width: 100%;
      height: 170px;
      margin-bottom: 24px;
      --h0: #37206f;
      --h1: #6a3fc4;
      --h2: color-mix(in srgb, #6a3fc4 22%, var(--canvas-bg));
      --h3: color-mix(in srgb, #6a3fc4 12%, var(--canvas-bg));
    }

    .mx-kicker {
      margin: 0 0 8px;
      font-family: var(--mono-caps);
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--muted);
    }

    .mx-title {
      margin: 0 0 12px;
      font-family: var(--serif);
      font-size: 27px;
      font-weight: 400;
      line-height: 1.15;
    }

    .mx-desc {
      margin: 0;
      font-size: 18px;
      line-height: 1.4;
    }

    @media (max-width: 1100px) {
      .mx-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 640px) {
      .mx-grid { grid-template-columns: 1fr; }
    }

    /* a matrix: its own view, its name the page's title; the cards, the
       page's own title and introduction hidden */
    body.mx-one :is(.mx-grid, .mx-main-title, .mx-top > .page-intro) {
      display: none;
    }

    .mx-view-kicker {
      margin: 0 0 14px;
    }

    /* the menu of matrices, as the Models page has its own: a row above
       the page, or in the margin to the left wherever it fits there */
    .mx-top {
      position: relative;
    }

    .mx-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 18px 28px;
      margin: 0 0 48px;
      font-family: var(--mono-caps);
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }

    .mx-tabs a {
      padding: 0 0 6px;
      border-bottom: 1.5px solid transparent;
      color: var(--muted);
      text-decoration: none;
      white-space: nowrap;
      transition: color 0.2s ease, border-color 0.2s ease;
    }

    .mx-tabs a:hover,
    .mx-tabs a[aria-current="true"] {
      color: var(--canvas-ink);
    }

    .mx-tabs a[aria-current="true"] {
      border-bottom-color: currentColor;
    }

    @media (min-width: 1440px) {
      .mx-tabs {
        position: absolute;
        top: 12px;
        left: calc((var(--wide-col) - 100vw) / 2 + 24px);
        flex-direction: column;
        align-items: flex-start;
        gap: 16px;
        margin: 0;
        font-size: 11px;
        /* (as wide as the margin allows, a longer name over two lines) */
        width: calc((100vw - var(--wide-col)) / 2 - 48px);
      }

      .mx-tabs a {
        width: fit-content;
        white-space: normal;
        line-height: 1.4;
      }
    }

    .mx-view[hidden] {
      display: none;
    }

    /* (each view fading in as it opens, as the Models page's do) */
    .mx-in {
      animation: mx-in 0.4s ease;
    }

    @keyframes mx-in {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: none; }
    }

    @media (prefers-reduced-motion: reduce) {
      .mx-in { animation: none; }
    }

    .mx-view {
      margin-top: 0;
      /* (room beneath, with no footer to follow) */
      padding-bottom: 160px;
    }

    .mx-back {
      margin: 0 0 40px;
      font-family: var(--mono-caps);
      font-size: 12px;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }

    .mx-back a,
    .mx-read a {
      color: var(--link-blue);
      text-decoration: none;
      border-bottom: 1px solid currentColor;
    }

    .mx-view-desc {
      max-width: 760px;
      margin: 0 0 48px;
      font-size: 22px;
      line-height: 1.4;
    }

    /* the matrices' intro narrower; Generative Dynamics Decomposed's description wider */
    .mx-top > .page-intro {
      max-width: 760px;
    }

    #generative-dynamics .mx-view-desc {
      max-width: 960px;
    }

    /* the table: the full width, its first column the row's name in IBM,
       the cells in the serif; scrolling sideways on narrow screens */
    .mx-scroll {
      overflow-x: auto;
      margin: 0 calc(-1 * min(24px, 2vw));
      padding: 0 min(24px, 2vw);
    }

    .mx-table {
      width: 100%;
      min-width: 980px;
      border-collapse: collapse;
      font-size: 17px;
      line-height: 1.38;
    }

    .mx-table th,
    .mx-table td {
      padding: 20px 22.5px 22.5px 0;
      text-align: left;
      vertical-align: top;
      border-top: 1px solid color-mix(in srgb, currentColor 16%, transparent);
    }

    /* the header row and the first column in two light tints of the
       accent: the header the deeper, the first column the paler */
    .mx-table {
      --mx-head: color-mix(in srgb, var(--link-blue) 16%, var(--canvas-bg));
      --mx-side: color-mix(in srgb, var(--link-blue) 7%, var(--canvas-bg));
    }

    /* (deeper in the dark theme, so the two still read apart) */
    html[data-theme="dark"] .mx-table {
      --mx-head: color-mix(in srgb, var(--link-blue) 30%, var(--canvas-bg));
      --mx-side: color-mix(in srgb, var(--link-blue) 14%, var(--canvas-bg));
    }

    .mx-table th:first-child,
    .mx-table td:first-child {
      padding-left: 22.5px;
    }

    .mx-table thead th {
      padding-top: 20px;
      padding-bottom: 17.5px;
      border-top: none;
      font-family: var(--mono-caps);
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--canvas-ink);
      background: var(--mx-head);
    }

    .mx-table tbody th {
      background: var(--mx-side);
    }

    .mx-table tbody th {
      width: 15%;
      font-family: 'IBM Plex Sans', sans-serif;
      font-size: 16px;
      font-weight: 600;
      line-height: 1.3;
    }

    .mx-table tbody th span {
      display: block;
      margin-top: 4px;
      font-weight: 400;
      font-size: 14px;
      color: var(--muted);
    }

    .mx-table tbody tr:first-child > * {
      border-top: none;
    }

    .mx-table td {
      padding-left: 22.5px;
    }

    .mx-table .mx-lead td {
      padding-top: 5px;
      border-top: none;
      font-style: italic;
      background: var(--mx-head);
    }

    .mx-table tbody tr:hover > td {
      background: color-mix(in srgb, var(--link-blue) 4%, transparent);
    }

    .mx-note {
      max-width: 760px;
      margin: 40px 0 0;
      font-size: 19px;
      font-style: italic;
      line-height: 1.4;
    }

    .mx-read {
      margin: 40px 0 0;
      font-family: var(--mono-caps);
      font-size: 12px;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }

    /* Matrix 3's diagram, after Generative Dynamics: Decomposed on The
       Metacrisis: one generator at a time, a system dynamic of the
       metastructure, above what it is at each scale of agency and in each
       civilisational structure; a selection reads across the table */
    .mx-dg {
      --dg-accent: var(--link-blue);
      --dg-tint: color-mix(in srgb, var(--link-blue) 9%, var(--canvas-bg));
      --dg-line: color-mix(in srgb, var(--canvas-ink) 32%, var(--canvas-bg));
      margin: 0 0 120px;
    }

    .mx-dg-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 6px 30px;
      border-bottom: 1px solid color-mix(in srgb, var(--canvas-ink) 14%, var(--canvas-bg));
      margin: 0 0 12px;
    }

    .mx-dg-tab {
      font: inherit;
      font-family: 'IBM Plex Sans', sans-serif;
      font-size: 15px;
      color: var(--muted);
      background: none;
      border: 0;
      border-bottom: 2px solid transparent;
      margin: 0 0 -1px;
      padding: 0 0 12px;
      cursor: pointer;
      transition: color 0.2s ease, border-color 0.2s ease;
    }

    .mx-dg-tab:hover {
      color: var(--canvas-ink);
    }

    .mx-dg-tab[aria-pressed="true"] {
      color: var(--canvas-ink);
      border-bottom-color: var(--dg-accent);
    }

    .mx-dg-figure {
      overflow-x: auto;
      margin: 56px 0 0;
    }

    .mx-dg-figure svg {
      display: block;
      width: 100%;
      min-width: 760px;
      height: auto;
    }

    .mx-dg-hint {
      font-family: 'IBM Plex Sans', sans-serif;
      font-size: 13px;
      color: var(--muted);
      margin: 40px 0 0;
    }

    .mx-dg text {
      fill: var(--canvas-ink);
    }

    .mx-dg text.dg-serif {
      font-family: var(--serif);
      font-weight: 600;
    }

    .mx-dg text.dg-small {
      font-family: 'IBM Plex Sans', sans-serif;
      fill: var(--muted);
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }

    .mx-dg .dg-rule {
      stroke: color-mix(in srgb, var(--canvas-ink) 14%, var(--canvas-bg));
      stroke-width: 1;
    }

    .mx-dg .dg-node,
    .mx-dg .dg-edge {
      cursor: pointer;
      outline: none;
    }

    .mx-dg .dg-box {
      fill: var(--canvas-bg);
      stroke: color-mix(in srgb, var(--canvas-ink) 16%, var(--canvas-bg));
      stroke-width: 1;
      filter: drop-shadow(0 2px 6px color-mix(in srgb, var(--canvas-ink) 9%, transparent));
      transition: fill 0.25s ease, stroke 0.25s ease;
    }

    .mx-dg .dg-node:hover .dg-box {
      stroke: color-mix(in srgb, var(--canvas-ink) 45%, var(--canvas-bg));
    }

    .mx-dg .dg-node.is-on .dg-box {
      fill: var(--dg-tint);
      stroke: var(--dg-accent);
      stroke-width: 1.75;
    }

    .mx-dg .dg-node.is-on text.dg-serif {
      fill: var(--dg-accent);
    }

    .mx-dg .dg-stroke {
      stroke: var(--dg-line);
      stroke-width: 1.5;
      fill: none;
      transition: stroke 0.25s ease;
    }

    .mx-dg .dg-arrowhead {
      fill: var(--dg-line);
      transition: fill 0.25s ease;
    }

    .mx-dg .dg-hit {
      stroke: transparent;
      stroke-width: 28;
      fill: none;
      pointer-events: stroke;
    }

    .mx-dg .dg-edge:hover .dg-stroke {
      stroke: var(--canvas-ink);
    }

    .mx-dg .dg-edge:hover .dg-arrowhead {
      fill: var(--canvas-ink);
    }

    .mx-dg .dg-edge.is-on .dg-stroke {
      stroke: var(--dg-accent);
      stroke-width: 2.5;
    }

    .mx-dg .dg-edge.is-on .dg-arrowhead {
      fill: var(--dg-accent);
    }

    .mx-dg :is(.dg-node, .dg-edge):focus-visible :is(.dg-box, .dg-stroke) {
      stroke: var(--dg-accent);
    }

    /* (the table read through the diagram: the chosen generator's column,
       and any chosen scales and structures, with the rest faded) */
    #generative-dynamics .mx-table :is(th, td) {
      transition: opacity 0.25s ease;
    }

    #generative-dynamics .mx-table .mx-faded {
      opacity: 0.28;
    }
  </style>
</head>
'''

i = HEAD.index('<body>')
j = HEAD.index('<main class="page-main">')
body_top = HEAD[i:j].replace('<body>', '<body class="no-band">')
foot_i = HEAD.index('<footer class="site-footer">')
foot_j = HEAD.index('<script>', foot_i)
footer = HEAD[foot_i:foot_j]
tail_i = HEAD.index('<a class="site-title"')
tail = HEAD[tail_i:]
tail = tail.replace('data-search-scope=".ov-sections" data-hide-until=".ov-top"', 'data-search-scope=".page-main"')
footer = re.sub(r'<div class="progress-pill.*?</div>\s*</div>\s*', '', footer, flags=re.S)
footer = footer.replace('data-show-after=".ov-top"', 'data-show-after=".page-title"')

tabs = '<nav class="mx-tabs" aria-label="Matrices"><a href="#" data-view="">All Matrices</a>' + ''.join('<a href="#%s" data-view="%s">%s</a>' % (m['id'], m['id'], m['title']) for m in M) + '</nav>'
main = '''<main class="page-main">
    <div class="wide-top mx-top">
    ''' + tabs + '''
    <h1 class="page-title mx-main-title"><a class="heading-link title-top" href="#">Matrices</a></h1>
    <p class="page-intro">The arguments of <a class="plain-link" href="../"><em>The Complex Emergence Model</em></a> set out as tables: its genealogy of models, its structural reductionisms, and the generative dynamics read through its structures.</p>
    <div class="mx-grid">''' + cards + '''</div>
    ''' + views + '''
    </div>
  </main>

  '''
script = '''<script>
    // a card opens its matrix (named in the address); All Matrices returns
    (function () {
      function route() {
        var id = location.hash.slice(1), view = id && document.getElementById(id);
        var one = !!(view && view.classList.contains('mx-view'));
        document.querySelectorAll('.mx-view').forEach(function (v) { v.hidden = v !== view; });
        document.body.classList.toggle('mx-one', one);
        document.querySelectorAll('.mx-tabs a').forEach(function (a) { a.setAttribute('aria-current', a.dataset.view === (one ? id : '') ? 'true' : 'false'); });
        window.scrollTo(0, 0);
        var shown = one ? view : document.querySelector('.mx-grid');
        if (shown) { shown.classList.remove('mx-in'); void shown.offsetWidth; shown.classList.add('mx-in'); }
      }
      window.addEventListener('hashchange', route);
      // (a card or the menu: the view changes in place, with no jump to the
      // matrix's anchor first; the page settles at the top as it fades in)
      document.addEventListener('click', function (e) {
        var a = e.target.closest('.mx-tabs a, a.mx-card');
        if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
        e.preventDefault();
        var id = a.getAttribute('href').slice(1);
        if (id === location.hash.slice(1)) return;
        history.pushState(null, '', id ? '#' + id : location.pathname);
        route();
      });
      window.addEventListener('popstate', route);
      // the article's section numbers, read from the article itself (as its
      // menu numbers them), so they follow any change to it
      fetch(new URL('../', location.href).href).then(function (r) { return r.text(); }).then(function (html) {
        var doc = new DOMParser().parseFromString(html, 'text/html');
        var ids = Array.prototype.filter.call(doc.querySelectorAll('.article-body > section[id]:not([data-toc="off"])'), function (sec) {
          return sec.querySelector(':scope > h2, :scope > h3');
        }).map(function (sec) { return sec.id; });
        document.querySelectorAll('.mx-kicker[data-secs]').forEach(function (k) {
          var n = k.dataset.secs.split(' ').map(function (id) { return ids.indexOf(id) + 1; }).filter(Boolean).sort(function (a, b) { return a - b; });
          if (!n.length) return;
          var run = n.length > 1 && n[n.length - 1] - n[0] === n.length - 1;
          var nums = n.length === 1 ? 'Section ' + n[0] : 'Sections ' + (run ? n[0] + '\u2013' + n[n.length - 1] : n.slice(0, -1).join(', ') + ' & ' + n[n.length - 1]);
          k.textContent = k.textContent.replace(/See Article Sections? .*$/, 'See Article ' + nums);
        });
      }).catch(function () {});
      route();
      // (arriving with a matrix named in the address: from the top of the page)
      if (document.body.classList.contains('mx-one')) {
        setTimeout(function () { window.scrollTo(0, 0); }, 0);
        window.addEventListener('load', function () { setTimeout(function () { window.scrollTo(0, 0); }, 30); });
      }
    })();
    // Matrix 3's diagram, drawn from the matrix itself: its columns the
    // generators, its rows the scales of agency and the structures
    (function () {
      var box = document.querySelector('#generative-dynamics .mx-dg');
      var table = document.querySelector('#generative-dynamics .mx-table');
      if (!box || !table) return;
      var tabs = box.querySelector('.mx-dg-tabs'), fig = box.querySelector('.mx-dg-figure');
      var NS = 'http://www.w3.org/2000/svg';
      var dec = document.createElement('textarea');
      function plain(h) { dec.innerHTML = h; return dec.value; }
      function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
      function wrap(text, n) {
        var lines = [], line = '';
        plain(text).split(/\\s+/).forEach(function (w) {
          var next = line ? line + ' ' + w : w;
          if (line && next.length > n) { lines.push(line); line = w; } else line = next;
        });
        if (line) lines.push(line);
        return lines;
      }
      function textBlock(x, y, lines, size, cls, lh) {
        var y0 = y - (lines.length - 1) * lh / 2;
        return '<text class="' + cls + '" x="' + x + '" y="' + y0 + '" font-size="' + size + '" text-anchor="middle" dominant-baseline="middle">' +
          lines.map(function (l, i) { return '<tspan x="' + x + '" dy="' + (i ? lh : 0) + '">' + esc(l) + '</tspan>'; }).join('') + '</text>';
      }
      function boxSvg(id, cx, cy, w, h, title, size, chars, sub, subY) {
        return '<g class="dg-node" data-id="' + id + '" tabindex="0" role="button" aria-label="' + esc(plain(title)) + '">' +
          '<rect class="dg-box" x="' + (cx - w / 2) + '" y="' + (cy - h / 2) + '" width="' + w + '" height="' + h + '" rx="14"/>' +
          textBlock(cx, cy - 8, wrap(title, chars), size, 'dg-serif', size * 1.18) +
          '<text class="dg-small" x="' + cx + '" y="' + subY + '" font-size="11" text-anchor="middle">' + esc(sub) + '</text></g>';
      }
      function elbowSvg(id, x1, y1, x2, y2, railY, label) {
        var end = y2 - 9, d = 'M' + x1 + ',' + y1 + ' V' + railY + ' H' + x2 + ' V' + end;
        return '<g class="dg-edge" data-id="' + id + '" tabindex="0" role="button" aria-label="' + esc(label) + '">' +
          '<path class="dg-stroke" d="' + d + '" stroke-linejoin="round"/>' +
          '<polygon class="dg-arrowhead" points="' + (x2 - 5.5) + ',' + (end - 1) + ' ' + (x2 + 5.5) + ',' + (end - 1) + ' ' + x2 + ',' + (y2 - 1) + '"/>' +
          '<path class="dg-hit" d="M' + x2 + ',' + railY + ' V' + end + '"/></g>';
      }
      var heads = Array.prototype.slice.call(table.querySelectorAll('thead tr:first-child th')).slice(1).map(function (th) { return th.textContent; });
      var parts = Array.prototype.map.call(table.querySelectorAll('tbody tr'), function (tr) {
        var th = tr.querySelector('th'), span = th.querySelector('span');
        return { name: span ? span.textContent : th.textContent, structure: th.firstChild.textContent.trim() };
      });
      var GX = 600, GY = 92, GW = 460, GH = 112, CY = 400, CW = 150, CH = 118;
      var XS = [105, 267, 429, 625, 787, 949, 1111];
      var GROUPS = [['Scales of Agency', 0, 3], ['Civilisational Structures', 3, 7]];
      var gen = 0, picks = [];
      tabs.innerHTML = heads.map(function (h, i) { return '<button class="mx-dg-tab" type="button" data-gen="' + i + '">' + esc(h) + '</button>'; }).join('');
      function draw() {
        var title = heads[gen], lines = '', cards = '', groups = '';
        GROUPS.forEach(function (g) {
          var x0 = XS[g[1]] - CW / 2, x1 = XS[g[2] - 1] + CW / 2, yb = CY - 8 + CH / 2;
          groups += '<line class="dg-rule" x1="' + x0 + '" y1="' + (yb + 22) + '" x2="' + x1 + '" y2="' + (yb + 22) + '"/>' +
            '<text class="dg-small" x="' + x0 + '" y="' + (yb + 44) + '" font-size="13">' + g[0] + '</text>';
        });
        parts.forEach(function (pt, i) {
          var top = GY - 8 + GH / 2, bot = CY - 8 - CH / 2;
          lines += elbowSvg('gd--part-' + i, GX, top, XS[i], bot, top + (bot - top) * 0.5, title + ' in the ' + pt.structure);
          cards += boxSvg('part-' + i, XS[i], CY - 8, CW, CH, pt.name, 18, 13, pt.structure, CY + CH / 2 - 20);
        });
        var g = boxSvg('gd', GX, GY - 8, GW, GH, title, 27, 30, 'Metastructure · System Dynamics', GY + GH / 2 - 20);
        fig.innerHTML = '<svg xmlns="' + NS + '" viewBox="0 20 1200 ' + (CY + CH / 2 + 50) + '" role="img" aria-label="' + esc(title) + ' decomposed">' +
          groups + '<g>' + lines + '</g><g>' + g + cards + '</g></svg>';
        tabs.querySelectorAll('.mx-dg-tab').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.gen === gen ? 'true' : 'false'); });
        paint();
      }
      function paint() {
        var root = fig.firstChild;
        root.querySelectorAll('.is-on').forEach(function (n) { n.classList.remove('is-on'); });
        var ids = picks.length ? picks : parts.map(function (pt, i) { return i; });
        ids.forEach(function (i) {
          var e = root.querySelector('.dg-edge[data-id="gd--part-' + i + '"]'), c = root.querySelector('.dg-node[data-id="part-' + i + '"]');
          if (e) { e.classList.add('is-on'); e.parentNode.appendChild(e); }
          if (c) c.classList.add('is-on');
        });
        root.querySelector('.dg-node[data-id="gd"]').classList.add('is-on');
        // (the table: the generator's column; with picks, their rows alone)
        table.querySelectorAll('tr').forEach(function (tr) {
          var body = tr.parentNode.tagName === 'TBODY', r = body ? Array.prototype.indexOf.call(tr.parentNode.children, tr) : -1;
          Array.prototype.forEach.call(tr.children, function (cell, c) {
            var off = (c > 0 && c !== gen + 1) || (body && picks.length && picks.indexOf(r) < 0);
            cell.classList.toggle('mx-faded', !!off);
          });
        });
      }
      function pick(el) {
        var id = el.getAttribute('data-id');
        if (id === 'gd') picks = [];
        else {
          var i = +id.replace(/^(gd--)?part-/, ''), k = picks.indexOf(i);
          if (k >= 0) picks.splice(k, 1); else picks.push(i);
        }
        paint();
      }
      fig.addEventListener('click', function (e) { var el = e.target.closest('.dg-edge, .dg-node'); if (el) pick(el); });
      fig.addEventListener('keydown', function (e) {
        if (e.key !== 'Enter' && e.key !== ' ') return;
        var el = e.target.closest('.dg-edge, .dg-node');
        if (el) { e.preventDefault(); pick(el); }
      });
      tabs.addEventListener('click', function (e) {
        var b = e.target.closest('.mx-dg-tab');
        if (b) { gen = +b.dataset.gen; picks = []; draw(); }
      });
      draw();
    })();
  </script>

  '''
html = head + STYLE + body_top + main + footer + script + tail
open('matrices/index.html', 'w').write(html)
print('ok', len(html))
