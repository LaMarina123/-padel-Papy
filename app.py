import os
import json
import base64
import html
import random
from datetime import datetime, timedelta
import streamlit as st
from fpdf import FPDF

st.set_page_config(page_title="Padel Addict Papys", page_icon="🎾", layout="wide")

# --- CODE ADMINISTRATEUR ---
ADMIN_CODE = "admin"

st.markdown("""
    <style>
    /* ---------- Bannière néon ---------- */
    .hero { position: relative; display: flex; align-items: center; gap: 1.2rem; overflow: hidden;
            background: linear-gradient(135deg, #0B1020 0%, #111827 55%, #1F2937 100%);
            border: 1px solid rgba(190, 242, 100, 0.35); border-radius: 22px;
            padding: 1.4rem 1.8rem; margin-bottom: 1rem;
            box-shadow: 0 0 30px rgba(190, 242, 100, 0.12); }
    .hero::after { content: ""; position: absolute; right: -60px; bottom: -80px; width: 240px; height: 240px;
                   border-radius: 50%; background: radial-gradient(circle, rgba(190, 242, 100, 0.35), transparent 70%); }
    .hero-ball { flex: 0 0 64px; height: 64px; border-radius: 50%; background: #BEF264;
                 display: flex; align-items: center; justify-content: center; font-size: 2rem;
                 box-shadow: 0 0 22px rgba(190, 242, 100, 0.55); }
    .hero-logo { height: 110px; width: auto; flex: 0 0 auto; border-radius: 14px; position: relative; z-index: 1; }
    .hero-title { font-size: 2.3rem; font-weight: 800; color: #FFFFFF; line-height: 1.1; letter-spacing: -0.02em; }
    .hero-title .accent { color: #BEF264; }
    .hero-sub { color: #9CA3AF; font-size: 0.95rem; margin-top: 0.3rem; }

    /* ---------- Indicateurs ---------- */
    .stat-row { display: flex; gap: 0.8rem; margin: 0.4rem 0 1rem 0; }
    .stat { flex: 1; background: #111827; border: 1px solid #374151; border-radius: 16px; padding: 0.7rem 1rem; text-align: center; }
    .stat-val { font-size: 1.7rem; font-weight: 800; color: #BEF264; line-height: 1.2; }
    .stat-lbl { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.08em; color: #9CA3AF; }

    /* ---------- Tour ---------- */
    .round-header { display: flex; align-items: center; gap: 0.8rem; margin: 0.8rem 0 1rem 0; }
    .round-num { width: 2.2rem; height: 2.2rem; border-radius: 50%; background: #BEF264; color: #111827;
                 font-weight: 800; display: flex; align-items: center; justify-content: center; }
    .round-title { font-weight: 800; font-size: 1.15rem; }
    .round-time { margin-left: auto; background: #111827; color: #BEF264; border: 1px solid #374151;
                  border-radius: 999px; padding: 0.15rem 0.8rem; font-size: 0.82rem; font-weight: 700; }

    /* ---------- Terrains ---------- */
    .court-card { background: #111827; color: #F9FAFB; border: 1px solid #374151; border-top: 4px solid #BEF264;
                  border-radius: 14px; padding: 0.9rem; margin-bottom: 0.7rem;
                  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.18); }
    .court-title { font-weight: 800; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.1em;
                   color: #BEF264; margin-bottom: 0.7rem; }
    .team { background: #1F2937; border-radius: 10px; padding: 0.55rem 0.8rem; font-weight: 600;
            color: #F9FAFB; line-height: 1.3; }
    .team-label { display: block; font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; color: #9CA3AF; }
    .vs { display: flex; align-items: center; gap: 0.5rem; margin: 0.45rem 0; }
    .vs::before, .vs::after { content: ""; flex: 1; height: 1px; background: #374151; }
    .vs span { background: #FB923C; color: #111827; font-weight: 800; font-size: 0.7rem;
               padding: 0.1rem 0.6rem; border-radius: 999px; letter-spacing: 0.12em; }
    .bench-card { background: #1F2937; border-left: 5px solid #FB923C; padding: 0.8rem 1rem;
                  border-radius: 12px; margin-top: 0.4rem; color: #FED7AA; }

    /* ---------- Onglets ---------- */
    .stTabs [data-baseweb="tab-list"] { gap: 0.4rem; flex-wrap: wrap; }
    .stTabs [data-baseweb="tab"] { border-radius: 999px; padding: 0.4rem 1.1rem; font-weight: 600; }
    .stTabs [aria-selected="true"] { background: #111827; }
    .stTabs [aria-selected="true"] p { color: #BEF264 !important; }
    .stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }

    /* ---------- Boutons ---------- */
    div.stButton > button, div.stDownloadButton > button { border-radius: 12px; font-weight: 600; transition: all 0.2s ease; }
    div.stButton > button:hover, div.stDownloadButton > button:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15); }
    div.stButton > button[kind="primary"], div.stButton > button[data-testid="stBaseButton-primary"],
    div.stDownloadButton > button[kind="primary"], div.stDownloadButton > button[data-testid="stBaseButton-primary"] {
        background: #BEF264 !important; border: none !important; }
    div.stButton > button[kind="primary"] *, div.stButton > button[data-testid="stBaseButton-primary"] *,
    div.stDownloadButton > button[kind="primary"] *, div.stDownloadButton > button[data-testid="stBaseButton-primary"] * {
        color: #111827 !important; font-weight: 700; }
    div.stButton > button[kind="primary"]:hover, div.stButton > button[data-testid="stBaseButton-primary"]:hover {
        box-shadow: 0 0 16px rgba(190, 242, 100, 0.6); }
    </style>
""", unsafe_allow_html=True)

# --- DICTIONNAIRE DE TRADUCTION ---
LANGUAGES = {
    "Français": {
        "subtitle": "Gestionnaire & Générateur de Matchs Intelligents",
        "config_title": "### ⚙️ Paramètres de Session",
        "tab_session": "⚙️ Session", "tab_matchs": "🎾 Matchs",
        "metric_players": "Joueurs", "metric_courts": "Terrains", "metric_rounds": "Tours",
        "empty_matches": "Aucun tirage pour le moment : choisissez les joueurs dans l'onglet Session, puis cliquez sur Générer les Matchs.",
        "lang_select": "Choisir la langue :",
        "session_date": "Date de la session :",
        "start_time": "Heure de début :",
        "courts_available": "Nombre de terrains disponibles :",
        "rental_time": "Temps de location total :",
        "match_duration": "Durée d'une partie :",
        "player_management": "🔒 Gestion de la Liste Padel Addict Papys ({})",
        "player_management_unlocked": "🔓 Gestion de la Liste Padel Addict Papys ({})",
        "admin_prompt": "Entrez le code administrateur pour modifier la liste :",
        "admin_placeholder": "Code admin...",
        "admin_unlock_btn": "🔑 Déverrouiller",
        "admin_lock_btn": "🔒 Verrouiller la rubrique",
        "admin_error": "❌ Code administrateur incorrect.",
        "add_placeholder": "Nom du joueur...",
        "add_btn": "➕ Ajouter",
        "del_placeholder": "-- Sélectionner un joueur à retirer --",
        "del_btn": "🗑️ Supprimer la sélection ({})",
        "del_list_title": "**Liste complète ({}) : cochez les joueurs à supprimer**",
        "level_label": "Niveau",
        "select_today": "🎯 Sélectionnez les joueurs présents aujourd'hui ({}) :",
        "select_placeholder": "Choisissez les joueurs...",
        "exclude_expander": "🚫 Exclure un ou plusieurs joueurs d'un tour précis (Optionnel)",
        "exclude_round_label": "Tour {} ({}) - Joueurs au repos forcé :",
        "exclude_placeholder": "Aucun joueur exclu",
        "error_min_players": "❌ Il vous faut au moins {} joueurs sélectionnés pour remplir {} terrains (Actuellement : {}).",
        "error_too_many_excluded": "❌ Tour {} : Trop de joueurs exclus ({}). Il ne reste que {} joueurs actifs pour {} places nécessaires.",
        "warning_fallback": "⚠️ Contrainte forte sur le Tour {} : {} paire(s) déjà vue(s) au minimum.",
        "pdf_title": "PADEL ADDICT PAPYS - {}",
        "pdf_time": "Heure",
        "pdf_court": "Terrain {}",
        "pdf_bench": "Joueurs au repos",
        "pdf_tour": "TOUR",
        "btn_generate": "🎲 Générer les Matchs",
        "btn_guide": "📖 Mode d'emploi (PDF)",
        "incomp_title": "**🚫 Équipes incompatibles ({})**",
        "incomp_p1": "Joueur 1",
        "incomp_p2": "Joueur 2",
        "incomp_add": "➕ Ajouter la paire",
        "warning_incomp": "⚠️ Tour {} : impossible de séparer {} paire(s) incompatible(s).",
        "btn_validate": "✅ Valider les matchs (historique)",
        "btn_validated": "✔️ Matchs enregistrés dans l'historique",
        "validate_hint": "Le tirage n'entre dans l'historique qu'après validation.",
        "btn_reset": "🔄 Réinitialiser les Tirages",
        "btn_download": "📥 Télécharger le Planning (PDF)",
        "pdf_filename": "Planning_Padel_Addict.pdf",
        "schedule_title": "### 🗓️ Programme des Matchs",
        "court_label": "🎾 Terrain",
        "team1_label": "Équipe 1 :",
        "team2_label": "Équipe 2 :",
        "bench_label": "⏳ <b>Sur le banc pour ce tour :</b> ",
        "stats_expander": "📊 Vérifier l'équilibre des temps de repos par joueur",
        "pause_unit": "pause(s)",
        "logo_info": "💡 Placez 'logo-padell-papy.png' à côté de app.py."
    },
    "English": {
        "subtitle": "Smart Match Manager & Generator",
        "config_title": "### ⚙️ Session Settings",
        "tab_session": "⚙️ Session", "tab_matchs": "🎾 Matches",
        "metric_players": "Players", "metric_courts": "Courts", "metric_rounds": "Rounds",
        "empty_matches": "No draw yet: pick today's players in the Session tab, then click Generate Matches.",
        "lang_select": "Choose language:",
        "session_date": "Session date:",
        "start_time": "Start time:",
        "courts_available": "Number of available courts:",
        "rental_time": "Total rental time:",
        "match_duration": "Match duration:",
        "player_management": "🔒 Padel Addict Papys Player List Management ({})",
        "player_management_unlocked": "🔓 Padel Addict Papys Player List Management ({})",
        "admin_prompt": "Enter admin code to edit the list:",
        "admin_placeholder": "Admin code...",
        "admin_unlock_btn": "🔑 Unlock",
        "admin_lock_btn": "🔒 Lock section",
        "admin_error": "❌ Incorrect admin code.",
        "add_placeholder": "Player name...",
        "add_btn": "➕ Add",
        "del_placeholder": "-- Select a player to remove --",
        "del_btn": "🗑️ Delete selected ({})",
        "del_list_title": "**Full list ({}): tick the players to remove**",
        "level_label": "Level",
        "select_today": "🎯 Select players present today ({}):",
        "select_placeholder": "Choose players...",
        "exclude_expander": "🚫 Exclude one or more players from a specific round (Optional)",
        "exclude_round_label": "Round {} ({}) - Forced bench players:",
        "exclude_placeholder": "No excluded player",
        "error_min_players": "❌ You need at least {} selected players to fill {} courts (Currently: {}).",
        "error_too_many_excluded": "❌ Round {}: Too many excluded players ({}). Only {} active players left for {} spots needed.",
        "warning_fallback": "⚠️ Tight constraint on Round {}: minimum {} repeated pair(s) applied.",
        "pdf_title": "PADEL ADDICT PAPYS - {}",
        "pdf_time": "Time",
        "pdf_court": "Court {}",
        "pdf_bench": "Resting players",
        "pdf_tour": "ROUND",
        "btn_generate": "🎲 Generate Matches",
        "btn_guide": "📖 User guide (PDF, in French)",
        "incomp_title": "**🚫 Incompatible teams ({})**",
        "incomp_p1": "Player 1",
        "incomp_p2": "Player 2",
        "incomp_add": "➕ Add pair",
        "warning_incomp": "⚠️ Round {}: could not separate {} incompatible pair(s).",
        "btn_validate": "✅ Confirm matches (history)",
        "btn_validated": "✔️ Matches saved to history",
        "validate_hint": "The draw is only added to history once confirmed.",
        "btn_reset": "🔄 Reset Draws",
        "btn_download": "📥 Download Schedule (PDF)",
        "pdf_filename": "Padel_Addict_Schedule.pdf",
        "schedule_title": "### 🗓️ Match Schedule",
        "court_label": "🎾 Court",
        "team1_label": "Team 1:",
        "team2_label": "Team 2:",
        "bench_label": "⏳ <b>On the bench for this round:</b> ",
        "stats_expander": "📊 Check bench balance per player",
        "pause_unit": "rest(s)",
        "logo_info": "💡 Place 'logo-padell-papy.png' next to app.py."
    },
    "Español": {
        "subtitle": "Gestor y Generador Inteligente de Partidos",
        "config_title": "### ⚙️ Configuración de la Sesión",
        "tab_session": "⚙️ Sesión", "tab_matchs": "🎾 Partidos",
        "metric_players": "Jugadores", "metric_courts": "Pistas", "metric_rounds": "Rondas",
        "empty_matches": "Aún no hay sorteo: elige los jugadores en la pestaña Sesión y pulsa Generar Partidos.",
        "lang_select": "Elegir idioma:",
        "session_date": "Fecha de la sesión:",
        "start_time": "Hora de inicio:",
        "courts_available": "Número de pistas disponibles:",
        "rental_time": "Tiempo total de alquiler:",
        "match_duration": "Duración de un partido:",
        "player_management": "🔒 Gestión de la Lista Padel Addict Papys ({})",
        "player_management_unlocked": "🔓 Gestión de la Lista Padel Addict Papys ({})",
        "admin_prompt": "Introduce el código de administrador para editar la lista:",
        "admin_placeholder": "Código admin...",
        "admin_unlock_btn": "🔑 Desbloquear",
        "admin_lock_btn": "🔒 Bloquear sección",
        "admin_error": "❌ Código de administrador incorrecto.",
        "add_placeholder": "Nombre del jugador...",
        "add_btn": "➕ Añadir",
        "del_placeholder": "-- Seleccionar un jugador para eliminar --",
        "del_btn": "🗑️ Eliminar selección ({})",
        "del_list_title": "**Lista completa ({}): marca los jugadores a eliminar**",
        "level_label": "Nivel",
        "select_today": "🎯 Selecciona los jugadores presentes hoy ({}):",
        "select_placeholder": "Elige los jugadores...",
        "exclude_expander": "🚫 Excluir a uno o más jugadores de una ronda específica (Opcional)",
        "exclude_round_label": "Ronda {} ({}) - Jugadores en descanso forzado:",
        "exclude_placeholder": "Ningún jugador excluido",
        "error_min_players": "❌ Necesitas al menos {} jugadores seleccionados para llenar {} pistas (Actualmente: {}).",
        "error_too_many_excluded": "❌ Ronda {}: Demasiados jugadores excluidos ({}). Solo quedan {} jugadores activos para {} plazas necesarias.",
        "warning_fallback": "⚠️ Restricción fuerte en la Ronda {}: se aplicó un mínimo de {} pareja(s) repetida(s).",
        "pdf_title": "PADEL ADDICT PAPYS - {}",
        "pdf_time": "Hora",
        "pdf_court": "Pista {}",
        "pdf_bench": "Jugadores en descanso",
        "pdf_tour": "RONDA",
        "btn_generate": "🎲 Generar Partidos",
        "btn_guide": "📖 Manual de uso (PDF, en francés)",
        "incomp_title": "**🚫 Equipos incompatibles ({})**",
        "incomp_p1": "Jugador 1",
        "incomp_p2": "Jugador 2",
        "incomp_add": "➕ Añadir pareja",
        "warning_incomp": "⚠️ Ronda {}: no se pudo separar {} pareja(s) incompatible(s).",
        "btn_validate": "✅ Validar partidos (historial)",
        "btn_validated": "✔️ Partidos guardados en el historial",
        "validate_hint": "El sorteo solo entra en el historial tras validarlo.",
        "btn_reset": "🔄 Reiniciar Sorteos",
        "btn_download": "📥 Descargar Horario (PDF)",
        "pdf_filename": "Horario_Padel_Addict.pdf",
        "schedule_title": "### 🗓️ Programa de Partidos",
        "court_label": "🎾 Pista",
        "team1_label": "Equipo 1:",
        "team2_label": "Equipo 2:",
        "bench_label": "⏳ <b>En el banquillo para esta ronda:</b> ",
        "stats_expander": "📊 Comprobar el equilibrio de descansos por jugador",
        "pause_unit": "descanso(s)",
        "logo_info": "💡 Coloca 'logo-padell-papy.png' junto a app.py."
    }
}

# --- INITIALISATION DE LA LANGUE ET DU STATUT ADMIN ---
if "lang" not in st.session_state:
    st.session_state.lang = "Français"

if "admin_unlocked" not in st.session_state:
    st.session_state.admin_unlocked = False

def logo_data_uri():
    dossier_app = os.path.dirname(os.path.abspath(__file__))
    for chemin_logo in (os.path.join(dossier_app, "logo-padell-papy.png"),):
        if os.path.exists(chemin_logo):
            try:
                with open(chemin_logo, "rb") as f_logo:
                    return "data:image/png;base64," + base64.b64encode(f_logo.read()).decode()
            except Exception:
                pass
    return None

logo_uri = logo_data_uri()
logo_html = f"<img class='hero-logo' src='{logo_uri}' alt='logo'>" if logo_uri else "<div class='hero-ball'>🎾</div>"
st.markdown(
    "<div class='hero'>"
    + logo_html
    + "<div><div class='hero-title'>Padel <span class='accent'>Addict</span> Papi</div>"
    + f"<div class='hero-sub'>{LANGUAGES[st.session_state.lang]['subtitle']}</div></div>"
    + "</div>",
    unsafe_allow_html=True
)

# --- GESTION DU FICHIER DE SAUVEGARDE ---
DB_FILE = "players_list.txt"

def load_players():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            players = [line.strip() for line in f.readlines() if line.strip()]
            if players:
                return players
    
    default_players = [
        "Gerald", "Marie-Noelle", "Rachide", "Massimo", "Claude",
        "Geoff", "Joanna", "Bernard", "Chris", "Fausta",
        "Elaine", "Carol", "Dave", "Peter", "Nathalie",
        "Jane", "Peter Teylor", "Sam", "TriinP", "Mario",
        "René", "Brian", "Eline", "Bo", "Richard"
    ]
    save_players(default_players)
    return default_players

def save_players(players_list):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        for player in sorted(players_list):
            f.write(f"{player}\n")

LEVELS_FILE = "players_levels.json"

def load_levels():
    try:
        with open(LEVELS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

def save_levels(levels):
    with open(LEVELS_FILE, "w", encoding="utf-8") as f:
        json.dump(levels, f, ensure_ascii=False, indent=2)

# --- PAIRES INCOMPATIBLES (jamais dans la même équipe) ---
INCOMP_FILE = "incompatible_pairs.json"

def load_incompatibles():
    try:
        with open(INCOMP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return []

def save_incompatibles(pairs):
    with open(INCOMP_FILE, "w", encoding="utf-8") as f:
        json.dump(pairs, f, ensure_ascii=False, indent=2)

def add_incompatible():
    a = st.session_state.get("incomp_a")
    b = st.session_state.get("incomp_b")
    if a and b and a != b:
        pair = sorted([a, b])
        if pair not in st.session_state.incompatibles:
            st.session_state.incompatibles.append(pair)
            save_incompatibles(st.session_state.incompatibles)
        st.session_state.incomp_a = None
        st.session_state.incomp_b = None

def remove_incompatible(pair):
    st.session_state.incompatibles.remove(pair)
    save_incompatibles(st.session_state.incompatibles)

# --- HISTORIQUE DES 3 DERNIÈRES SESSIONS DE JEU ---
HISTORY_FILE = "match_history.json"

def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

def save_history(date_key, rounds):
    # Un nouveau tirage à la même date remplace le précédent
    history = load_history()
    history[date_key] = [[[c["t1"], c["t2"]] for c in r["courts"]] for r in rounds]
    # On garde la date tirée et les 3 sessions les plus récentes
    keep = set(sorted(history)[-3:]) | {date_key} | set(sorted(d for d in history if d < date_key)[-3:])
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump({d: history[d] for d in sorted(keep)}, f, ensure_ascii=False)

def recent_pairs(date_key):
    # Partenaires et joueurs d'un même terrain lors des 3 sessions précédentes
    history = load_history()
    partners, court_mates = {}, {}
    previous = sorted((d for d in history if d < date_key), reverse=True)[:3]
    for weight, day in zip((3, 2, 1), previous):  # la plus récente compte le plus
        for round_courts in history[day]:
            for t1, t2 in round_courts:
                for team in (t1, t2):
                    key = frozenset(team)
                    partners[key] = partners.get(key, 0) + weight
                four = t1 + t2
                for i, x in enumerate(four):
                    for y in four[i + 1:]:
                        key = frozenset((x, y))
                        court_mates[key] = court_mates.get(key, 0) + weight
    return partners, court_mates

if "levels" not in st.session_state:
    st.session_state.levels = load_levels()

if "incompatibles" not in st.session_state:
    st.session_state.incompatibles = load_incompatibles()

if "players" not in st.session_state:
    st.session_state.players = load_players()

if "rounds_results" not in st.session_state:
    st.session_state.rounds_results = None

if "bench_stats" not in st.session_state:
    st.session_state.bench_stats = None

if "rounds_date" not in st.session_state:
    st.session_state.rounds_date = None

if "rounds_validated" not in st.session_state:
    st.session_state.rounds_validated = False

# --- MODE D'EMPLOI ---
guide_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mode-emploi.pdf")
if st.session_state.admin_unlocked and os.path.exists(guide_path):
    with open(guide_path, "rb") as f_guide:
        st.download_button(
            LANGUAGES[st.session_state.lang]["btn_guide"],
            data=f_guide.read(),
            file_name="mode-emploi-padel-addict.pdf",
            mime="application/pdf",
            key="btn_guide"
        )

tab_session, tab_matchs = st.tabs([
    LANGUAGES[st.session_state.lang]["tab_session"],
    LANGUAGES[st.session_state.lang]["tab_matchs"],
])

with tab_session:
    col_config, col_players = st.columns(2)

    with col_config:
        t = LANGUAGES[st.session_state.lang]
        st.markdown(t["config_title"])

        col_d1, col_d2 = st.columns(2)
        with col_d1:
            session_date = st.date_input(t["session_date"], value=datetime.today(), format="DD/MM/YYYY", key="di_session_date")
        with col_d2:
            start_time = st.time_input(t["start_time"], value=datetime.strptime("09:00", "%H:%M").time(), step=600, key="ti_start_time")

        court_count = st.selectbox(t["courts_available"], [1, 2, 3, 4], index=3, key="sb_court_count")
        total_time_str = st.selectbox(t["rental_time"], ["1h30 (90 min)", "2h00 (120 min)"], index=0, key="sb_total_time")
        total_time = 90 if "90" in total_time_str else 120
        match_time = st.selectbox(t["match_duration"], [20, 30, 60, 90], index=3, key="sb_match_time")


    with col_players:
        t = LANGUAGES[st.session_state.lang]
    
        # --- RUBRIQUE VERROUILLÉE PAR CODE ADMIN ---
        expander_label = (
            t["player_management_unlocked"].format(len(st.session_state.players))
            if st.session_state.admin_unlocked
            else t["player_management"].format(len(st.session_state.players))
        )
    
        with st.expander(expander_label, expanded=st.session_state.admin_unlocked):
            if not st.session_state.admin_unlocked:
                st.caption(t["admin_prompt"])
                col_pwd, col_unlock = st.columns([3, 1])
                with col_pwd:
                    entered_code = st.text_input(
                        t["admin_prompt"],
                        type="password",
                        placeholder=t["admin_placeholder"],
                        label_visibility="collapsed",
                        key="admin_code_input"
                    )
                with col_unlock:
                    if st.button(t["admin_unlock_btn"], use_container_width=True, key="btn_admin_unlock"):
                        if entered_code == ADMIN_CODE:
                            st.session_state.admin_unlocked = True
                            st.rerun()
                        else:
                            st.error(t["admin_error"])
            else:
                col_add_input, col_add_btn = st.columns([3, 1])
                with col_add_input:
                    new_player = st.text_input(t["add_placeholder"], key="add_player_input", label_visibility="collapsed", placeholder=t["add_placeholder"])
                with col_add_btn:
                    if st.button(t["add_btn"], use_container_width=True, key="btn_add_player"):
                        cleaned_name = new_player.strip()
                        if cleaned_name and cleaned_name not in st.session_state.players:
                            st.session_state.players.append(cleaned_name)
                            save_players(st.session_state.players)
                            st.rerun()

                st.markdown(t["del_list_title"].format(len(st.session_state.players)))
                cols_del = st.columns(2)
                to_delete = []
                levels_changed = False
                for idx, name in enumerate(sorted(st.session_state.players, key=str.lower)):
                    with cols_del[idx % 2]:
                        col_name, col_level = st.columns([3, 2])
                        with col_name:
                            if st.checkbox(name, key=f"chk_del_{name}"):
                                to_delete.append(name)
                        with col_level:
                            current = st.session_state.levels.get(name)
                            level = st.selectbox(
                                f"{t['level_label']} {name}",
                                [None, 1, 2, 3, 4, 5],
                                index=current or 0,
                                format_func=lambda v: f"{t['level_label']} {v or '-'}",
                                label_visibility="collapsed",
                                key=f"level_{name}"
                            )
                            if level != current:
                                if level is None:
                                    st.session_state.levels.pop(name, None)
                                else:
                                    st.session_state.levels[name] = level
                                levels_changed = True
                if levels_changed:
                    save_levels(st.session_state.levels)

                if st.button(t["del_btn"].format(len(to_delete)), use_container_width=True, disabled=not to_delete, key="btn_del_player"):
                    st.session_state.players = [p for p in st.session_state.players if p not in to_delete]
                    save_players(st.session_state.players)
                    # Retirer aussi les joueurs supprimés des sélections en cours
                    for k in list(st.session_state.keys()):
                        if k == "ms_players_today" or str(k).startswith("excl_round_"):
                            st.session_state[k] = [p for p in st.session_state[k] if p not in to_delete]
                    for name in to_delete:
                        del st.session_state[f"chk_del_{name}"]
                        st.session_state.levels.pop(name, None)
                    save_levels(st.session_state.levels)
                    st.session_state.incompatibles = [
                        pair for pair in st.session_state.incompatibles if not set(pair) & set(to_delete)
                    ]
                    save_incompatibles(st.session_state.incompatibles)
                    st.session_state.pop("incomp_a", None)
                    st.session_state.pop("incomp_b", None)
                    st.rerun()

                st.markdown(t["incomp_title"].format(len(st.session_state.incompatibles)))
                col_a, col_b = st.columns(2)
                noms = sorted(st.session_state.players, key=str.lower)
                with col_a:
                    first = st.selectbox(t["incomp_p1"], noms, index=None, placeholder="...", key="incomp_a")
                with col_b:
                    second = st.selectbox(t["incomp_p2"], [n for n in noms if n != first], index=None, placeholder="...", key="incomp_b")
                st.button(t["incomp_add"], on_click=add_incompatible, disabled=not (first and second),
                          use_container_width=True, key="btn_add_incomp")
                for pair in st.session_state.incompatibles:
                    col_pair, col_rm = st.columns([4, 1])
                    with col_pair:
                        st.write(f"{pair[0]} ✖ {pair[1]}")
                    with col_rm:
                        st.button("🗑️", on_click=remove_incompatible, args=(pair,), key=f"rm_incomp_{pair[0]}_{pair[1]}")

                if st.button(t["admin_lock_btn"], use_container_width=True, key="btn_admin_lock"):
                    st.session_state.admin_unlocked = False
                    st.rerun()

        st.markdown("---")
        current_selected = st.session_state.get("ms_players_today", [])
    
        selected_players = st.multiselect(
            t["select_today"].format(len(current_selected)),
            options=sorted(st.session_state.players),
            default=current_selected,  
            placeholder=t["select_placeholder"],
            key="ms_players_today"
        )

        # --- SECTION : EXCLUSIONS PAR TOUR ---
        excluded_by_round = {}
        if selected_players:
            total_rounds_preview = total_time // match_time
            preview_dt = datetime.combine(session_date, start_time)
            with st.expander(t["exclude_expander"], expanded=False):
                for r in range(1, total_rounds_preview + 1):
                    r_time_str = preview_dt.strftime("%H:%M")
                    preview_dt += timedelta(minutes=match_time)
                
                    prev_excl = [p for p in st.session_state.get(f"excl_round_{r}", []) if p in selected_players]
                
                    excluded_by_round[r] = st.multiselect(
                        t["exclude_round_label"].format(r, r_time_str),
                        options=sorted(selected_players),
                        default=prev_excl,
                        placeholder=t["exclude_placeholder"],
                        key=f"excl_round_{r}"
                    )

def run_rotation():
    t = LANGUAGES[st.session_state.lang]
    players_needed = court_count * 4
    if len(selected_players) < players_needed:
        st.error(t["error_min_players"].format(players_needed, court_count, len(selected_players)))
        return

    total_rounds = total_time // match_time

    # Vérification préalable des exclusions sur chaque tour
    for r in range(1, total_rounds + 1):
        excl_count = len(excluded_by_round.get(r, []))
        active_count = len(selected_players) - excl_count
        if active_count < players_needed:
            st.error(t["error_too_many_excluded"].format(r, excl_count, active_count, players_needed))
            return

    rounds = []
    bench_count = {p: 0 for p in selected_players}
    bench_pair_history = {p: {other: 0 for other in selected_players} for p in selected_players}
    partner_history = {p: set() for p in selected_players}
    last_bench = set()
    date_key = session_date.isoformat()
    recent_partners, recent_court = recent_pairs(date_key)
    current_dt = datetime.combine(session_date, start_time)
    forbidden = {frozenset(pair) for pair in st.session_state.incompatibles}

    for r in range(1, total_rounds + 1):
        round_time_str = current_dt.strftime("%H:%M")
        current_dt += timedelta(minutes=match_time)

        forced_bench = set(excluded_by_round.get(r, []))
        next_forced_bench = set(excluded_by_round.get(r + 1, []))
        num_bench_needed = len(selected_players) - players_needed
        extra_bench_needed = num_bench_needed - len(forced_bench)

        candidates = [p for p in selected_players if p not in forced_bench]

        if extra_bench_needed <= 0:
            bench_players = list(forced_bench)
        else:
            def bench_priority(p):
                return (
                    bench_count[p],
                    1 if p in last_bench else 0,
                    1 if p in next_forced_bench else 0
                )

            candidates.sort(key=bench_priority)
            cutoff_score = bench_priority(candidates[extra_bench_needed - 1])

            locked_bench = [p for p in candidates if bench_priority(p) < cutoff_score]
            tied_candidates = [p for p in candidates if bench_priority(p) == cutoff_score]
            slots_to_fill = extra_bench_needed - len(locked_bench)

            best_extra_bench = None
            min_bench_overlap = float("inf")

            for _ in range(500):
                sample_tied = random.sample(tied_candidates, slots_to_fill)
                trial_bench = list(forced_bench) + locked_bench + sample_tied
                overlap = 0
                for i in range(len(trial_bench)):
                    for j in range(i + 1, len(trial_bench)):
                        overlap += bench_pair_history[trial_bench[i]][trial_bench[j]]
                if overlap < min_bench_overlap:
                    min_bench_overlap = overlap
                    best_extra_bench = sample_tied
                    if min_bench_overlap == 0:
                        break

            bench_players = list(forced_bench) + locked_bench + best_extra_bench

        for p in bench_players:
            bench_count[p] += 1
        for i in range(len(bench_players)):
            for j in range(i + 1, len(bench_players)):
                p1, p2 = bench_players[i], bench_players[j]
                bench_pair_history[p1][p2] += 1
                bench_pair_history[p2][p1] += 1

        bench_set = set(bench_players)
        round_players = [p for p in selected_players if p not in bench_set]

        best_courts = None
        min_duplicates = float("inf")
        best_score = (float("inf"), float("inf"), float("inf"))

        levels = st.session_state.levels
        def level_of(p):
            return levels.get(p, 3)  # joueur sans niveau = 3

        for attempt in range(3000):
            # Les plus forts sur le terrain 1, puis les suivants ; hasard entre joueurs de même niveau
            random.shuffle(round_players)
            ranked = sorted(round_players, key=level_of, reverse=True)
            # Si les niveaux empêchent de séparer une paire incompatible, on mélange les terrains
            if attempt >= 1500 and best_score[0] > 0:
                ranked = list(round_players)
            temp_courts = []
            clashes = 0
            duplicates = 0
            recent = 0

            for c in range(court_count):
                a1, a2, a3, a4 = ranked[c * 4:c * 4 + 4]
                splits = [((a1, a2), (a3, a4)), ((a1, a3), (a2, a4)), ((a1, a4), (a2, a3))]
                random.shuffle(splits)

                def split_score(split):
                    repeats = sum(1 for x, y in split if y in partner_history[x])
                    gap = sum(abs(level_of(x) - level_of(y)) for x, y in split)
                    old = sum(recent_partners.get(frozenset(team), 0) for team in split)
                    clash = sum(1 for team in split if frozenset(team) in forbidden)
                    return (clash, repeats, old, gap)

                (p1, p2), (p3, p4) = min(splits, key=split_score)
                clash, repeats, old, _ = split_score(((p1, p2), (p3, p4)))
                clashes += clash
                duplicates += repeats
                four = (p1, p2, p3, p4)
                recent += 10 * old + sum(
                    recent_court.get(frozenset((x, y)), 0)
                    for i, x in enumerate(four) for y in four[i + 1:]
                )
                temp_courts.append({
                    "court": c + 1,
                    "t1": [p1, p2],
                    "t2": [p3, p4]
                })

            if (clashes, duplicates, recent) < best_score:
                best_score = (clashes, duplicates, recent)
                min_duplicates = duplicates
                best_courts = temp_courts
                if best_score == (0, 0, 0):
                    break

        if best_score[0] > 0:
            st.warning(t["warning_incomp"].format(r, best_score[0]))

        if min_duplicates > 0:
            st.warning(t["warning_fallback"].format(r, min_duplicates))

        for court in best_courts:
            t1_p1, t1_p2 = court["t1"]
            t2_p1, t2_p2 = court["t2"]
            partner_history[t1_p1].add(t1_p2)
            partner_history[t1_p2].add(t1_p1)
            partner_history[t2_p1].add(t2_p2)
            partner_history[t2_p2].add(t2_p1)

        rounds.append({
            "round_num": r,
            "time_str": round_time_str,
            "duration_str": f"{match_time} min",
            "courts": best_courts,
            "bench": sorted(bench_players)
        })
        last_bench = bench_set

    st.session_state.rounds_results = rounds
    st.session_state.bench_stats = bench_count
    # L'historique n'est écrit qu'à la validation (voir validate_matches)
    st.session_state.rounds_date = date_key
    st.session_state.rounds_validated = False

def validate_matches():
    save_history(st.session_state.rounds_date, st.session_state.rounds_results)
    st.session_state.rounds_validated = True

def encode_latin1(text):
    return text.encode("latin-1", "replace").decode("latin-1")

def generate_pdf(rounds):
    t = LANGUAGES[st.session_state.lang]
    pdf_filename = t["pdf_filename"]
    
    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=12)
    pdf.add_page()
    
    date_formatted = session_date.strftime("%d/%m/%Y")
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 12, encode_latin1(t["pdf_title"].format(date_formatted)), ln=True, align="C")
    pdf.ln(3)
    
    num_courts = len(rounds[0]["courts"]) if rounds else court_count
    usable_width = 277.0
    w_time = 28.0
    w_bench = 62.0
    w_court = (usable_width - w_time - w_bench) / num_courts
    
    header_h = 11.0
    pdf.set_fill_color(205, 208, 211)
    pdf.set_draw_color(130, 130, 130)
    pdf.set_line_width(0.3)
    pdf.set_font("Helvetica", "B", 10)
    
    pdf.cell(w_time, header_h, encode_latin1(t["pdf_time"]), border=1, align="C", fill=True)
    for c_idx in range(1, num_courts + 1):
        pdf.cell(w_court, header_h, encode_latin1(t["pdf_court"].format(c_idx)), border=1, align="C", fill=True)
    pdf.cell(w_bench, header_h, encode_latin1(t["pdf_bench"]), border=1, align="C", fill=True)
    pdf.ln()
    
    row_h = 21.0
    for idx, r in enumerate(rounds):
        if pdf.get_y() + row_h > 198:
            pdf.add_page()
            pdf.set_fill_color(205, 208, 211)
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(w_time, header_h, encode_latin1(t["pdf_time"]), border=1, align="C", fill=True)
            for c_idx in range(1, num_courts + 1):
                pdf.cell(w_court, header_h, encode_latin1(t["pdf_court"].format(c_idx)), border=1, align="C", fill=True)
            pdf.cell(w_bench, header_h, encode_latin1(t["pdf_bench"]), border=1, align="C", fill=True)
            pdf.ln()
            
        is_shaded = (idx % 2 == 1)
        if is_shaded:
            pdf.set_fill_color(242, 243, 245)
        else:
            pdf.set_fill_color(255, 255, 255)
            
        x_start = pdf.get_x()
        y_start = pdf.get_y()
        
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(w_time, row_h, encode_latin1(r.get("time_str", "")), border=1, align="C", fill=True)
        
        for c in r["courts"]:
            x_cell = pdf.get_x()
            pdf.rect(x_cell, y_start, w_court, row_h, style="DF")
            
            t1_str = f"{c['t1'][0]} + {c['t1'][1]}"
            t2_str = f"{c['t2'][0]} + {c['t2'][1]}"
            
            pdf.set_xy(x_cell, y_start + 3.0)
            pdf.set_font("Helvetica", "", 9.5)
            pdf.cell(w_court, 5.0, encode_latin1(t1_str), align="C")
            
            pdf.set_xy(x_cell, y_start + 8.0)
            pdf.set_font("Helvetica", "B", 9.0)
            pdf.cell(w_court, 5.0, "VS", align="C")
            
            pdf.set_xy(x_cell, y_start + 13.0)
            pdf.set_font("Helvetica", "", 9.5)
            pdf.cell(w_court, 5.0, encode_latin1(t2_str), align="C")
            
            pdf.set_xy(x_cell + w_court, y_start)
            
        x_bench = pdf.get_x()
        pdf.rect(x_bench, y_start, w_bench, row_h, style="DF")
        bench_text = ", ".join(r["bench"]) if r["bench"] else "-"
        pdf.set_font("Helvetica", "", 9.5)
        
        lines_est = pdf.multi_cell(w_bench - 4, 5.0, encode_latin1(bench_text), split_only=True)
        total_txt_h = len(lines_est) * 5.0
        y_offset = max(2.0, (row_h - total_txt_h) / 2.0)
        pdf.set_xy(x_bench + 2, y_start + y_offset)
        pdf.multi_cell(w_bench - 4, 5.0, encode_latin1(bench_text), align="C")
        
        pdf.set_xy(x_start, y_start + row_h)

    pdf.output(pdf_filename)
    return pdf_filename

t = LANGUAGES[st.session_state.lang]

with tab_matchs:
    total_rounds_session = total_time // match_time
    stats_slot = st.empty()

    col_b1, col_b2, col_b3 = st.columns(3)

    with col_b1:
        if st.button(t["btn_generate"], use_container_width=True, type="primary", key="btn_generate_matches"):
            run_rotation()

    with col_b2:
        if st.button(t["btn_reset"], use_container_width=True, key="btn_reset_draws"):
            st.session_state.rounds_results = None
            st.session_state.bench_stats = None
            st.rerun()

    nb_rounds_generes = len(st.session_state.rounds_results or [])
    stats_slot.markdown(
        "<div class='stat-row'>"
        f"<div class='stat'><div class='stat-val'>{len(selected_players)}</div><div class='stat-lbl'>{t['metric_players']}</div></div>"
        f"<div class='stat'><div class='stat-val'>{court_count}</div><div class='stat-lbl'>{t['metric_courts']}</div></div>"
        f"<div class='stat'><div class='stat-val'>{total_rounds_session}</div><div class='stat-lbl'>{t['metric_rounds']}</div></div>"
        "</div>",
        unsafe_allow_html=True
    )

    if not st.session_state.rounds_results:
        st.info(t["empty_matches"])
    else:
        with col_b3:
            pdf_file = generate_pdf(st.session_state.rounds_results)
            with open(pdf_file, "rb") as f:
                st.download_button(
                    label=t["btn_download"],
                    data=f,
                    file_name=t["pdf_filename"],
                    mime="application/pdf",
                    use_container_width=True
                )

        validated = st.session_state.rounds_validated
        st.button(
            t["btn_validated"] if validated else t["btn_validate"],
            on_click=validate_matches,
            disabled=validated,
            use_container_width=True,
            type="secondary" if validated else "primary",
            key="btn_validate_matches"
        )
        if not validated:
            st.caption(t["validate_hint"])

        if st.session_state.bench_stats:
            with st.expander(t["stats_expander"], expanded=False):
                stats_sorted = sorted(st.session_state.bench_stats.items(), key=lambda x: (-x[1], x[0]))
                cols_stats = st.columns(4)
                for idx, (player_name, count) in enumerate(stats_sorted):
                    with cols_stats[idx % 4]:
                        st.write(f"**{player_name}** : {count} {t['pause_unit']}")

        st.markdown(t["schedule_title"])

        # Un onglet par tour
        rounds_list = st.session_state.rounds_results
        round_tabs = st.tabs([
            f"{t['pdf_tour']} {r['round_num']} · {r.get('time_str', '')}" for r in rounds_list
        ])

        for tab_round, r in zip(round_tabs, rounds_list):
            with tab_round:
                st.markdown(
                    f"<div class='round-header'><span class='round-num'>{r['round_num']}</span>"
                    f"<span class='round-title'>{t['pdf_tour']} {r['round_num']}</span>"
                    f"<span class='round-time'>🕒 {r.get('time_str', '')} · {r['duration_str']}</span></div>",
                    unsafe_allow_html=True
                )

                court_cols = st.columns(len(r['courts']))
                for i, c in enumerate(r['courts']):
                    with court_cols[i]:
                        st.markdown(
                            "<div class='court-card'>"
                            f"<div class='court-title'>{t['court_label']} {c['court']}</div>"
                            f"<div class='team'><span class='team-label'>{t['team1_label']}</span>"
                            f"{html.escape(c['t1'][0])} + {html.escape(c['t1'][1])}</div>"
                            "<div class='vs'><span>VS</span></div>"
                            f"<div class='team'><span class='team-label'>{t['team2_label']}</span>"
                            f"{html.escape(c['t2'][0])} + {html.escape(c['t2'][1])}</div>"
                            "</div>",
                            unsafe_allow_html=True
                        )

                if r['bench']:
                    bench_names = html.escape(", ".join(r['bench']))
                    st.markdown(f"<div class='bench-card'>{t['bench_label']}{bench_names}</div>", unsafe_allow_html=True)
