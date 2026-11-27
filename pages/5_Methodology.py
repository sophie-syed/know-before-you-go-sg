import streamlit as st

from kbyg.core import load_places
from kbyg.ui import hero, setup_page


setup_page("Methodology", "🧪")
hero(
    "How this website works",
    "Follow how official data becomes a personalised outing, how the AI guide is kept grounded, and what the prototype cannot yet do.",
)

st.markdown(
    """
    <style>
    .method-card {background:rgba(255,255,255,.62); border:1.5px solid #C7D9D0; border-radius:18px; padding:1.1rem 1.2rem; margin:.5rem 0 1rem; height:100%;}
    .method-card h4 {color:#183F3A; margin:0 0 .55rem;}
    .method-card p {margin:.25rem 0; line-height:1.55;}
    .method-flow {display:flex; flex-wrap:wrap; align-items:center; gap:.42rem; margin:.7rem 0 .35rem;}
    .method-step {padding:.55rem .72rem; border-radius:12px; font-weight:750; color:#183F3A; background:#E8F0EC; border:1px solid #C7D9D0;}
    .method-step.input {background:#DDEAF6;}
    .method-step.logic {background:#FFF0C8;}
    .method-step.ai {background:#F7DDEE;}
    .method-step.output {background:#E5EDCF;}
    .method-arrow {color:#71817D; font-weight:900;}
    .method-note {color:#6C7F79; font-size:.92rem; line-height:1.45;}
    .method-table {width:100%; border-collapse:collapse; font-size:.95rem;}
    .method-table th,.method-table td {padding:.65rem .7rem; border-bottom:1px solid #D7E1DA; text-align:left; vertical-align:top;}
    .method-table th {color:#58716B; background:#F1F5EC;}
    .method-table td:first-child {font-weight:750; color:#183F3A; width:34%;}
    div[data-testid="stElementContainer"]:has(div[data-testid="stGraphVizChart"]),
    div[data-testid="stElementContainer"]:has(div[data-testid="stGraphVizChart"]) > div[data-testid="stFullScreenFrame"],
    div[data-testid="stElementContainer"]:has(div[data-testid="stGraphVizChart"]) > div[data-testid="stFullScreenFrame"] > div {width:100% !important; max-width:100% !important;}
    div[data-testid="stGraphVizChart"] {display:flex; justify-content:center; width:100%;}
    div[data-testid="stGraphVizChart"] svg {width:min(100%, 680px) !important; height:auto !important;}
    @media(max-width:720px){.method-arrow{transform:rotate(90deg); margin:0 .2rem}.method-flow{flex-direction:column;align-items:stretch}.method-step{text-align:center}}
    </style>
    """,
    unsafe_allow_html=True,
)

places = load_places()
monument_count = sum(place.place_type == "National monument" for place in places)
historic_count = sum(place.place_type == "Historic site" for place in places)

st.subheader("1. Overall system architecture")
st.markdown(
    """
    <div class="method-card">
      <h4>System overview</h4>
      <p>Know Before You Go SG combines <b>official heritage records</b>, <b>deterministic route-planning logic</b> and a <b>grounded LLM explanation layer</b>. The LLM does not select places or calculate routes. It receives only the records selected by the application and turns them into a clearer story or answer.</p>
      <div class="method-flow">
        <span class="method-step input">User preferences or question</span><span class="method-arrow">→</span>
        <span class="method-step logic">Rule-based selection</span><span class="method-arrow">→</span>
        <span class="method-step logic">Official context assembly</span><span class="method-arrow">→</span>
        <span class="method-step ai">Grounded LLM call</span><span class="method-arrow">→</span>
        <span class="method-step output">Route, story and sources</span>
      </div>
      <p class="method-note">The interface, route logic and fallback content continue to work without an AI call. OneMap walking estimates are optional.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tech_col, evidence_col = st.columns(2)
with tech_col:
    st.markdown(
        """
        <div class="method-card"><h4>Technologies</h4>
        <table class="method-table">
          <tr><td>Frontend</td><td>Streamlit</td></tr>
          <tr><td>Language</td><td>Python</td></tr>
          <tr><td>LLM</td><td>OpenAI Responses API</td></tr>
          <tr><td>Data handling</td><td>GeoJSON and pandas</td></tr>
          <tr><td>Routing</td><td>Haversine estimates; optional SLA OneMap</td></tr>
          <tr><td>Deployment</td><td>GitHub and Streamlit Community Cloud</td></tr>
        </table></div>
        """,
        unsafe_allow_html=True,
    )
with evidence_col:
    st.markdown(
        f"""
        <div class="method-card"><h4>Evidence layer</h4>
        <table class="method-table">
          <tr><td>Total places</td><td>{len(places)}</td></tr>
          <tr><td>National monuments</td><td>{monument_count}</td></tr>
          <tr><td>Historic sites</td><td>{historic_count}</td></tr>
          <tr><td>Core datasets</td><td>2 NHB GeoJSON snapshots</td></tr>
          <tr><td>Enrichment</td><td>Selected Roots.gov.sg and NHB context</td></tr>
          <tr><td>LLM retrieval</td><td>Exact selected records; no vector database</td></tr>
        </table></div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("2. Data preparation and evidence handling")
st.markdown(
    """
    <div class="method-card">
      <h4>Government data preparation</h4>
      <div class="method-flow">
        <span class="method-step input">NHB monuments + historic sites</span><span class="method-arrow">→</span>
        <span class="method-step logic">Read GeoJSON</span><span class="method-arrow">→</span>
        <span class="method-step logic">Keep valid Point records</span><span class="method-arrow">→</span>
        <span class="method-step logic">Normalise names, addresses and links</span><span class="method-arrow">→</span>
        <span class="method-step output">Sorted place catalogue</span>
      </div>
      <p class="method-note">At runtime, each place has a stable ID, name, type, coordinates, address, official description, Roots.gov.sg link and photo field. Selected places also receive verified supplemental official context and a visit-status label when the record explicitly identifies a former or demolished site.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
- **No embedding or chunking pipeline:** the dataset is small and structured, so the app retrieves the exact selected place records directly.
- **Source boundaries:** official dataset text and named NHB/Roots.gov.sg context form the factual evidence supplied to the LLM.
- **Photo handling:** the app tries a current NHB image first, then validated reusable sources with visible attribution; it does not ask the LLM to identify photographs.
- **Freshness:** local snapshots make the prototype stable, but the app does not claim that operating details are live.
    """
)

st.subheader("3. Use cases and process workflows")
st.markdown("#### 3.1 Personalised heritage outing planner")
st.graphviz_chart(
    """
    digraph Planner {
      rankdir=TB;
      graph [pad="0.10", nodesep="0.20", ranksep="0.28", size="6.2,8.2!", ratio="compress", bgcolor="transparent"];
      node [shape=box, style="rounded,filled", color="#9AA5A1", fontsize=10, margin="0.13,0.08", fontname="Arial"];
      edge [color="#7D8B86", arrowsize=0.60, fontsize=9, fontname="Arial"];
      start [label="Start", fillcolor="#F0EFEC"];
      input [label="Choose area, time, walking limit,\ninterests, audience and guide style", fillcolor="#DDEAF6"];
      validate [label="Validate bounded selections", shape=diamond, fillcolor="#F0EFEC"];
      load [label="Load 177 normalised\nofficial place records", fillcolor="#FFF0C8"];
      filter [label="Filter by search radius\nand excluded current stops", fillcolor="#FFF0C8"];
      score [label="Score official text against\nselected interest keywords", fillcolor="#FFF0C8"];
      shortlist [label="Rank and keep\ntop 24 candidates", fillcolor="#FFF0C8"];
      order [label="Nearest-neighbour ordering\nwith interest preference", fillcolor="#FFF0C8"];
      limits [label="Add stop within time\nand distance limits?", shape=diamond, fillcolor="#F0EFEC"];
      route [label="Create 2–6-stop itinerary\nand route metrics", fillcolor="#E5EDCF"];
      context [label="Assemble selected official records,\nvisit status and source links", fillcolor="#FFF0C8"];
      ai [label="OpenAI key available?", shape=diamond, fillcolor="#F0EFEC"];
      llm [label="Generate grounded route story\nfor audience and style", fillcolor="#F7DDEE"];
      fallback [label="Use deterministic fallback story", fillcolor="#FFF0C8"];
      display [label="Display story, itinerary, photos,\nmap, Google Maps and download", fillcolor="#E5EDCF"];
      action [label="Try different stops?", shape=diamond, fillcolor="#F0EFEC"];
      end [label="End", fillcolor="#F0EFEC"];
      warning [label="Show validation message", fillcolor="#FFF0C8"];
      noroute [label="Explain that no route fits", fillcolor="#FFF0C8"];

      start -> input -> validate;
      validate -> warning [label="No"];
      warning -> input [style=dashed];
      validate -> load [label="Yes"];
      load -> filter -> score -> shortlist -> order -> limits;
      limits -> noroute [label="No places"];
      limits -> route [label="Stops fit"];
      route -> context -> ai;
      ai -> llm [label="Yes"];
      ai -> fallback [label="No / error"];
      llm -> display;
      fallback -> display;
      display -> action;
      action -> filter [label="Yes", style=dashed];
      action -> end [label="No"];
    }
    """,
    width="content",
)
with st.expander("How the outing-planner workflow operates", expanded=True):
    st.markdown(
        """
1. **Capture preferences:** Streamlit collects only generic choices; no live location or identity is requested.
2. **Retrieve candidates:** the chosen neighbourhood supplies a fixed coordinate. The app keeps places within a calculated search radius and excludes the current route when the visitor asks for alternatives.
3. **Rank and order:** official names, descriptions and addresses are matched against declared interest keywords. The top 24 candidates are ordered using proximity with a small interest preference.
4. **Apply constraints:** the app assumes 4.5 km/h and 15 minutes per stop, then skips additional stops that exceed the selected limits.
5. **Prepare the evidence:** only the final stops, official descriptions, source links, explicit visit-status labels and selected supplemental official notes are assembled for the story.
6. **Generate or fall back:** the LLM writes the explanation when configured. If it is unavailable, the deterministic route and official content remain usable.
7. **Present and continue:** the visitor receives multiple formats and can open the route in Google Maps, download it or generate different stops using the same preferences.
        """
    )

st.markdown("#### 3.2 Grounded cultural guide")
st.graphviz_chart(
    """
    digraph Guide {
      rankdir=TB;
      graph [pad="0.10", nodesep="0.20", ranksep="0.28", size="6.2,7.2!", ratio="compress", bgcolor="transparent"];
      node [shape=box, style="rounded,filled", color="#9AA5A1", fontsize=10, margin="0.13,0.08", fontname="Arial"];
      edge [color="#7D8B86", arrowsize=0.60, fontsize=9, fontname="Arial"];
      start [label="Start", fillcolor="#F0EFEC"];
      browse [label="Filter, search or use Surprise Me", fillcolor="#DDEAF6"];
      match [label="Matching places found?", shape=diamond, fillcolor="#F0EFEC"];
      none [label="Show no-match message", fillcolor="#FFF0C8"];
      select [label="Select one official heritage place", fillcolor="#DDEAF6"];
      ask [label="Choose a suggested question or\ntype a natural-language question", fillcolor="#DDEAF6"];
      context [label="Build exact place context:\nrecord + status + official notes + URL", fillcolor="#FFF0C8"];
      ai [label="OpenAI key available?", shape=diamond, fillcolor="#F0EFEC"];
      official [label="Show official record only", fillcolor="#E5EDCF"];
      guard [label="Combine developer guardrails,\naudience, context and question", fillcolor="#FFF0C8"];
      llm [label="Generate grounded answer\nunder 300 words", fillcolor="#F7DDEE"];
      output [label="Display answer, photograph,\nvisit prompt and official source", fillcolor="#E5EDCF"];
      another [label="Explore or ask again?", shape=diamond, fillcolor="#F0EFEC"];
      end [label="End", fillcolor="#F0EFEC"];

      start -> browse -> match;
      match -> none [label="No"];
      none -> browse [style=dashed];
      match -> select [label="Yes"];
      select -> ask -> context -> ai;
      ai -> official [label="No"];
      ai -> guard [label="Yes"];
      guard -> llm -> output;
      official -> output;
      output -> another;
      another -> browse [label="Yes", style=dashed];
      another -> end [label="No"];
    }
    """,
    width="content",
)
with st.expander("How the cultural-guide workflow operates", expanded=True):
    st.markdown(
        """
1. **Discover a place:** filters and search narrow the structured catalogue. Surprise Me selects from the current filtered set and avoids repeats within the session until the set is exhausted.
2. **Capture the question:** the visitor can use a suggested prompt or type a natural-language question and select an audience.
3. **Retrieve exact evidence:** the selected place—not a semantic similarity search—determines which official record and verified supplemental context are supplied.
4. **Apply grounding instructions:** the developer prompt prohibits invented dates, access details, architecture, events and other unsupported claims. Missing information must be identified as unknown.
5. **Generate the answer:** one OpenAI Responses API call produces a concise answer and ends with the most relevant official source.
6. **Preserve the evidence:** the answer appears beside the government description, photograph attribution and Roots.gov.sg link so the visitor can inspect the source directly.
        """
    )

st.subheader("4. Grounding and prompt design")
st.markdown(
    """
    <div class="method-card">
      <h4>Bounded context pipeline</h4>
      <div class="method-flow">
        <span class="method-step input">Selected route or place</span><span class="method-arrow">→</span>
        <span class="method-step logic">Exact official record</span><span class="method-arrow">→</span>
        <span class="method-step logic">Status + verified official notes</span><span class="method-arrow">→</span>
        <span class="method-step ai">Developer guardrails + user request</span><span class="method-arrow">→</span>
        <span class="method-step output">Explanation + official source</span>
      </div>
      <p class="method-note">This is a lightweight retrieval-grounding pattern rather than vector-search RAG. Structured record selection makes the evidence path simple and auditable for this dataset.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

ground_col, session_col = st.columns(2)
with ground_col:
    st.markdown(
        """
        <div class="method-card"><h4>LLM instructions</h4>
        <ul>
          <li>Use only the supplied official context.</li>
          <li>Do not invent unsupported historical or visitor information.</li>
          <li>Explain significance, not merely age or location.</li>
          <li>Distinguish monuments from commemorative markers.</li>
          <li>State when the evidence cannot answer.</li>
          <li>Keep answers concise and include an official source.</li>
        </ul></div>
        """,
        unsafe_allow_html=True,
    )
with session_col:
    st.markdown(
        """
        <div class="method-card"><h4>Session and fallback behaviour</h4>
        <ul>
          <li>Route preferences and results stay in Streamlit session state.</li>
          <li>Surprise Me history prevents immediate repeats.</li>
          <li>Changing place prevents an old answer appearing under a new record.</li>
          <li>Missing API access leaves official records and deterministic routes available.</li>
          <li>No account, saved profile or cross-session memory is created.</li>
        </ul></div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("5. Recommendation logic")
st.write(
    "The app—not the LLM—selects route stops. It calculates straight-line distance using the "
    "Haversine formula, counts declared interest-keyword matches in official text, and orders a "
    "short candidate list using a nearest-neighbour heuristic. Every stop adds an assumed "
    "15-minute visit. Candidates that would exceed the user’s time or walking limit are removed."
)

with st.expander("Exact rules used by this prototype"):
    st.markdown(
        """
| Stage | Rule used |
|---|---|
| Starting point | Uses a fixed coordinate for the selected neighbourhood, not the visitor’s live location. |
| Nearby places | Searches within the selected walking limit × 0.8 + 0.5 km, capped at 4.5 km. |
| Interest matching | Searches each place’s official name, description and address for predefined keywords. |
| Interest score | Each matched keyword adds 2 points, up to 3 matches for each selected interest. |
| Record bonus | Adds 1 point when the government record contains a description. |
| Monument bonus | Adds 1 point for a national monument. |
| Candidate shortlist | Sorts by interest match, then proximity and name; the first 24 places form the candidate pool. |
| Stop ordering | Selects a nearby next stop, with a small preference for stronger interest matches. |
| Number of stops | Allows 2–6 stops depending on the time available. |
| Visit time | Assumes 15 minutes at every stop. |
| Walking pace | Assumes 4.5 km per hour when OneMap is not configured. |
| Route limits | Skips an additional stop when it would exceed the selected time or walking-distance limit. |
| Distance estimate | Adds straight-line distances from the starting point through successive stops; it does not include a return journey. |
| Try different stops | Excludes the current places and runs the same selection rules again. |

**What influences the route?** Starting area, available time, maximum walking distance and interests.

**What influences only the AI explanation?** The selected audience and guide style. The LLM does not choose stops or calculate distances.
        """
    )

st.subheader("6. Privacy and safeguards")
st.markdown(
    """
- The app requests no name, NRIC, address, account or precise live location.
- User preferences are held only in the current Streamlit session.
- Every place card preserves the official Roots.gov.sg link.
- Estimates are labelled as estimates.
- Changing operational information is deliberately excluded from generated answers.
"""
)

st.subheader("7. Limitations and future improvements")
st.markdown(
    """
- **Accessibility information:** The NHB geospatial datasets do not consistently state whether entrances, paths, parking, seating or toilets are wheelchair accessible. The prototype therefore does not guess or label a missing value as “not accessible”. Future work could use verified venue information or Google Places accessibility fields, while clearly distinguishing **reported accessible**, **reported not accessible** and **information unavailable**.
- **Opening hours:** Historic markers and outdoor sites may not have opening hours, while operating venues can change their hours for holidays, events or renovations. Google Places could supply current hours, but requires a separately managed API key, billing and attribution. Users are directed to official sources and Google Maps to verify before travelling.
- **Walking routes:** Without a configured OneMap token, distance and time use straight-line estimates rather than turn-by-turn, step-free routing. A OneMap access token currently expires after three days and would need regular regeneration; this educational deployment deliberately avoids depending on that short-lived credential so the live demonstration remains stable. Even OneMap walking estimates do not guarantee a wheelchair-accessible path.
- **Heritage photographs:** The NHB dataset generally supplies one photograph per place. Additional gallery images would require separate licensing and place-by-place verification.
- **Coverage and freshness:** The app reflects the included government-data snapshot. A place may be temporarily closed, under renovation or otherwise inaccessible after the dataset was published.
- **Curated evidence, not open-web browsing:** The LLM receives only selected NHB datasets and verified context from Roots.gov.sg, NHB heritage resources and other named public-sector sources. It cannot roam the open internet. This reduces unsupported claims, but also means some places have less detail than others.
- **AI explanations:** The cultural guide is instructed to use only the curated evidence supplied with the request, but generated wording can still be incomplete or inaccurate. Official source links remain the authority.
- **Prototype scope:** Accounts, saved outings, visited-place collections, real-time crowd information and live location tracking are deliberately excluded.
"""
)

st.info(
    "Future priority: add verified visit-planning information only when its source, update date "
    "and unknown values can be shown transparently."
)

st.subheader("8. Assignment requirements demonstrated")
st.caption("Use this table as a quick guide to where each capstone requirement is demonstrated.")
st.markdown(
    """
    <style>
    .requirements-wrap {overflow-x:auto; margin:.75rem 0 1.5rem; border:1.5px solid #B8D5C6; border-radius:18px;}
    .requirements-table {width:100%; border-collapse:collapse; table-layout:fixed; background:rgba(255,255,255,.45);}
    .requirements-table th,.requirements-table td {padding:.85rem .9rem; border-bottom:1px solid #D7E1DA; border-right:1px solid #D7E1DA; vertical-align:top; text-align:left; white-space:normal; overflow-wrap:anywhere; line-height:1.45;}
    .requirements-table th {background:#F1F5EC; color:#58716B; font-weight:800;}
    .requirements-table th:nth-child(1) {width:25%;}
    .requirements-table th:nth-child(2) {width:48%;}
    .requirements-table th:nth-child(3) {width:27%;}
    .requirements-table td:first-child {font-weight:750; color:#183F3A;}
    .requirements-table tr:last-child td {border-bottom:0;}
    .requirements-table th:last-child,.requirements-table td:last-child {border-right:0;}
    @media (max-width:720px) {
      .requirements-table {min-width:720px; font-size:.92rem;}
      .requirements-table th,.requirements-table td {padding:.7rem;}
    }
    </style>
    <div class="requirements-wrap"><table class="requirements-table">
      <thead><tr><th>Requirement</th><th>How this app demonstrates it</th><th>Where to see it</th></tr></thead>
      <tbody>
        <tr><td>Two complete use cases</td><td>Personalised outing planning and grounded exploration of an individual heritage place.</td><td>Plan My Outing; Explore Heritage Places</td></tr>
        <tr><td>Official, publicly accessible information</td><td>Uses NHB National Monuments and Historic Sites datasets, Roots.gov.sg records and optional SLA OneMap routing.</td><td>Place cards, source links, About Us</td></tr>
        <tr><td>Non-identifying personalisation</td><td>Adapts routes using area, time, walking comfort, interests, audience and guide style without requesting names or sensitive data.</td><td>Plan My Outing form</td></tr>
        <tr><td>Interactive explanations and follow-ups</td><td>Creates route stories and answers suggested or natural-language cultural questions using curated official evidence.</td><td>Route Story tab; Ask the Cultural Guide</td></tr>
        <tr><td>Effective presentation formats</td><td>Uses forms, summary metrics, itinerary tables, maps, photographs, stop cards, downloadable guides and Google Maps hand-off.</td><td>Generated outing; heritage place records</td></tr>
        <tr><td>About Us and Methodology documentation</td><td>Documents scope, objectives, system architecture, data preparation, deterministic rules, LLM grounding, safeguards, limitations and one detailed process diagram per use case.</td><td>About Us; Methodology</td></tr>
        <tr><td>Deployment and safeguards</td><td>Runs on Streamlit Community Cloud with password protection and the required educational-prototype disclaimer.</td><td>Live app entry page</td></tr>
      </tbody>
    </table></div>
    """,
    unsafe_allow_html=True,
)
