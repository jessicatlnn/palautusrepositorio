const playerCards = document.querySelectorAll('[data-player="1"] .move-card');
const opponentCards = document.querySelectorAll('.opponent-choice');
const playButton = document.querySelector('#play-button');
const opponentDisplay = document.querySelector('#opponent-display');

let playerMove = null;
let opponentMove = null;

function selectCard(cards, selectedCard) {
    cards.forEach((card) => card.classList.remove('selected'));
    selectedCard.classList.add('selected');
}

function updateFriendButton() {
    if (playButton) {
        playButton.disabled = !(playerMove && opponentMove);
    }
}

playerCards.forEach((card) => {
    card.addEventListener('click', async () => {
        if (opponentCards.length) {
            playerMove = card.dataset.move;
            selectCard(playerCards, card);
            updateFriendButton();
            return;
        }

        await playMove(card.dataset.move);
    });
});

opponentCards.forEach((card) => {
    card.addEventListener('click', () => {
        opponentMove = card.dataset.move;
        selectCard(opponentCards, card);
        updateFriendButton();
    });
});

if (playButton) {
    playButton.addEventListener('click', async () => {
        if (!playerMove || !opponentMove) return;
        await playMove(playerMove, opponentMove);
    });
}

async function playMove(player, opponent = null) {
    const body = opponent ? { player, opponent } : { player };

    const response = await fetch('/play', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
    });

    if (!response.ok) {
        return;
    }

    const data = await response.json();
    updateScore(data.state);
    updateResult(data.result, data.result_type);
    updateHistory(data.state.history);

    if (data.state.peli_paattynyt) {
        document.querySelectorAll('.move-card').forEach((card) => {
            card.disabled = true;
        });
    }

    if (opponentDisplay) {
        opponentDisplay.classList.remove('reveal');
        void opponentDisplay.offsetWidth;
        opponentDisplay.classList.add('reveal');
        opponentDisplay.querySelector('.opponent-symbol').textContent = data.opponent;
        opponentDisplay.querySelector('.opponent-name').textContent = data.result;
    }

    if (playButton) {
        playerMove = null;
        opponentMove = null;
        document.querySelectorAll('.move-card').forEach((card) => card.classList.remove('selected'));
        updateFriendButton();
    }
}

function updateScore(state) {
    document.querySelector('#player-score').textContent = state.ekan_pisteet;
    document.querySelector('#tie-score').textContent = state.tasapelit;
    document.querySelector('#opponent-score').textContent = state.tokan_pisteet;
}

function updateResult(result, type) {
    const resultElement = document.querySelector('#round-result');
    const character = document.querySelector('#happy-character');
    resultElement.className = `round-result ${type}`;
    resultElement.textContent = result;

    character.classList.toggle('happy', type === 'win');
    character.setAttribute('aria-label', type === 'win' ? 'Iloinen pikkuhahmo' : 'Pikkuhahmo');
}

function updateHistory(history) {
    const list = document.querySelector('#history-list');

    if (!history.length) {
        list.innerHTML = '<p class="empty-history">Ensimmäinen kierros odottaa.</p>';
        return;
    }

    list.innerHTML = history.map((round) => `
        <article class="history-row ${round.type}">
            <span class="round-number">#${round.number}</span>
            <span class="round-move">${round.player}</span>
            <span class="round-verb">対</span>
            <span class="round-move">${round.opponent}</span>
            <strong>${round.result}</strong>
        </article>
    `).join('');
}
