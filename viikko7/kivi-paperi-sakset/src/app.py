import os
import secrets
from threading import Lock
from uuid import uuid4

from flask import Flask, jsonify, redirect, render_template, request, session

from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

_games = {}
_games_lock = Lock()

MOVES = {
    "k": {"label": "Kivi", "symbol": "石"},
    "p": {"label": "Paperi", "symbol": "紙"},
    "s": {"label": "Sakset", "symbol": "鋏"},
}

MODE_NAMES = {
    "friend": "Ystävä vastaan",
    "ai": "Tekoälyä vastaan",
    "memory": "Muistavaa tekoälyä vastaan",
}


def _game_for_session():
    if "player_id" not in session:
        session["player_id"] = uuid4().hex

    player_id = session["player_id"]
    mode = session.get("mode", "ai")

    with _games_lock:
        if player_id not in _games:
            _games[player_id] = {"mode": mode, "game": _new_game(mode), "history": []}
        elif _games[player_id]["mode"] != mode:
            _games[player_id] = {"mode": mode, "game": _new_game(mode), "history": []}

    return player_id


def _new_game(mode):
    if mode == "friend":
        return KPSPelaajaVsPelaaja()
    if mode == "memory":
        return KPSParempiTekoaly()
    return KPSTekoaly()


def _state(player_id):
    with _games_lock:
        saved = _games[player_id]
        game = saved["game"]
        tuomari = game.tuomari
        return {
            "mode": saved["mode"],
            "mode_name": MODE_NAMES[saved["mode"]],
            "ekan_pisteet": tuomari.ekan_pisteet,
            "tokan_pisteet": tuomari.tokan_pisteet,
            "tasapelit": tuomari.tasapelit,
            "peli_paattynyt": tuomari.onko_peli_paattynyt(),
            "voittaja": tuomari.voittaja(),
            "history": list(saved["history"]),
        }


def _round_result(before, after):
    if after["tasapelit"] > before["tasapelit"]:
        return "Tasapeli", "tie"
    if after["ekan_pisteet"] > before["ekan_pisteet"]:
        return "Sait pisteen!", "win"
    return "Vastustaja sai pisteen", "lose"


@app.route("/")
def index():
    player_id = _game_for_session()
    return render_template("index.html", state=_state(player_id), moves=MOVES)


@app.route("/mode", methods=["POST"])
def change_mode():
    mode = request.form.get("mode", "ai")
    if mode not in MODE_NAMES:
        mode = "ai"
    session["mode"] = mode
    player_id = _game_for_session()

    with _games_lock:
        _games[player_id] = {"mode": mode, "game": _new_game(mode), "history": []}

    return redirect("/")


@app.route("/play", methods=["POST"])
def play():
    player_id = _game_for_session()

    with _games_lock:
        saved = _games[player_id]
        game = saved["game"]
        mode = saved["mode"]

        tuomari = game.tuomari
        before = {
            "ekan_pisteet": tuomari.ekan_pisteet,
            "tokan_pisteet": tuomari.tokan_pisteet,
            "tasapelit": tuomari.tasapelit,
        }

        json_data = request.get_json(silent=True)
        if isinstance(json_data, dict):
            ekan_siirto = json_data.get("player", "")
        else:
            ekan_siirto = request.form.get("player", "")

        if mode == "friend":
            if isinstance(json_data, dict):
                tokan_siirto = json_data.get("opponent", "")
            else:
                tokan_siirto = request.form.get("opponent", "")
            move = game.pelaa_kierros(ekan_siirto, tokan_siirto)
        else:
            move = game.pelaa_kierros(ekan_siirto)

        if move is None:
            return jsonify({"error": "Valitse k, p tai s."}), 400

        after = {
            "ekan_pisteet": tuomari.ekan_pisteet,
            "tokan_pisteet": tuomari.tokan_pisteet,
            "tasapelit": tuomari.tasapelit,
        }

        result, result_type = _round_result(before, after)
        if tuomari.onko_peli_paattynyt():
            if tuomari.voittaja() == "eka":
                result = "Sinä voitit pelin!"
            else:
                result = "Vastustaja voitti pelin!"
        round_number = len(saved["history"])
        saved["history"].insert(0, {
            "number": round_number + 1,
            "player": MOVES.get(ekan_siirto, MOVES["k"])["symbol"],
            "opponent": MOVES.get(move, MOVES["k"])["symbol"],
            "result": result,
            "type": result_type,
        })
        saved["history"] = saved["history"][:8]

    state = _state(player_id)
    return jsonify({"state": state, "result": result, "result_type": result_type, "opponent": MOVES[move]["symbol"]})


@app.route("/reset", methods=["POST"])
def reset():
    player_id = _game_for_session()
    mode = session.get("mode", "ai")

    with _games_lock:
        _games[player_id] = {"mode": mode, "game": _new_game(mode), "history": []}

    return redirect("/")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
