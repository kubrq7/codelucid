/*
 * CodeLucid - ortak quiz motoru (Soru Laboratuvarı)
 * Tüm quiz sayfaları bu dosyayı kullanır. Metinler window.I18N içinden gelir (aktif dil).
 * Dil değişince (TR/EN) sayfa yenilenir; motor ilerlemeyi sessionStorage'a yazıp geri yükler,
 * böylece kullanıcı kaldığı soruda devam eder.
 */
(function () {
    'use strict';

    var wrapper = document.querySelector('.quiz-wrapper');
    if (!wrapper) { return; }

    var I18N = window.I18N || {};
    var quizId = wrapper.getAttribute('data-quiz-id') || 'quiz';
    var STORE_KEY = 'codelucid:quiz:' + quizId;

    var views = Array.prototype.slice.call(wrapper.querySelectorAll('.question-view'));
    var total = views.length;
    var actionBtn = document.getElementById('controlActionBtn');
    var restartBtn = document.getElementById('restartQuizBtn');
    var progressBarFill = document.getElementById('progressBarFill');
    var currentIdxLabel = document.getElementById('currentIdxLabel');
    var progressBox = document.getElementById('progressSubsystem');
    var formEl = document.getElementById('spaQuizEngine');
    var resultsEl = document.getElementById('resultsMatrixView');

    // Durum: seçilen şık sırası (null = henüz seçilmedi), değerlendirme kilidi, bitti mi
    var state = { index: 0, answers: [], locked: false, finished: false };
    var i;
    for (i = 0; i < total; i++) { state.answers.push(null); }

    function text(key, fallback) {
        return (I18N && I18N[key]) ? I18N[key] : fallback;
    }

    function correctIndex(view) {
        return parseInt(view.getAttribute('data-answer'), 10);
    }

    function optionNodes(view) {
        return view.querySelectorAll('.option-node');
    }

    function syncProgress() {
        var shown = Math.min(state.index + 1, total);
        progressBarFill.style.width = ((state.finished ? total : state.index) / total * 100) + '%';
        currentIdxLabel.textContent = shown;
    }

    function setButton(label, disabled) {
        actionBtn.textContent = label;
        actionBtn.disabled = disabled;
    }

    function countCorrect() {
        var score = 0, k;
        for (k = 0; k < total; k++) {
            if (state.answers[k] !== null && state.answers[k] === correctIndex(views[k])) { score++; }
        }
        return score;
    }

    function clearMarks(view) {
        var nodes = optionNodes(view), k;
        for (k = 0; k < nodes.length; k++) {
            nodes[k].classList.remove('selected-state', 'locked-state', 'eval-correct', 'eval-incorrect');
            nodes[k].querySelector('input').checked = false;
        }
        var explanation = view.querySelector('.explanation-card');
        if (explanation) { explanation.style.display = 'none'; }
    }

    function markSelected(view, optionIdx) {
        var nodes = optionNodes(view), k;
        for (k = 0; k < nodes.length; k++) {
            nodes[k].classList.toggle('selected-state', k === optionIdx);
        }
        if (nodes[optionIdx]) { nodes[optionIdx].querySelector('input').checked = true; }
    }

    // Seçilen cevabı değerlendirir (doğru/yanlış renklerini ve açıklamayı gösterir)
    function markEvaluated(view, chosenIdx) {
        var nodes = optionNodes(view), right = correctIndex(view), k;
        for (k = 0; k < nodes.length; k++) {
            nodes[k].classList.remove('selected-state');
            nodes[k].classList.add('locked-state');
            if (k === right) { nodes[k].classList.add('eval-correct'); }
        }
        if (chosenIdx !== null && chosenIdx !== right && nodes[chosenIdx]) {
            nodes[chosenIdx].classList.add('eval-incorrect');
            var explanation = view.querySelector('.explanation-card');
            if (explanation) { explanation.style.display = 'block'; }
        }
    }

    function showQuestion(idx) {
        for (var k = 0; k < total; k++) { views[k].classList.toggle('active', k === idx); }
        state.index = idx;
        syncProgress();
    }

    function lastLabel() {
        return state.index === total - 1
            ? text('quiz_finish', 'Finish Evaluation')
            : text('quiz_next', 'Next Question');
    }

    function showResults() {
        state.finished = true;
        var score = countCorrect();
        var ratio = total ? score / total : 0;
        var kind = ratio === 1 ? 'perfect' : (ratio >= 0.7 ? 'good' : 'fail');

        document.getElementById('finalMetricScore').textContent = score + '/' + total;
        document.getElementById('feedbackHeadline').textContent = text('quiz_' + kind + '_title', '');
        document.getElementById('feedbackSubtext').textContent = text('quiz_' + kind + '_text', '');

        resultsEl.classList.remove('perfect', 'good', 'fail');
        resultsEl.classList.add(kind);
        resultsEl.style.setProperty('display', 'flex', 'important');
        progressBox.style.display = 'none';
        formEl.style.display = 'none';
        progressBarFill.style.width = '100%';
    }

    function scrollToTop() {
        try { wrapper.scrollIntoView({ block: 'start', behavior: 'smooth' }); } catch (e) { /* eski tarayıcı */ }
    }

    // --- Etkileşimler -------------------------------------------------------
    views.forEach(function (view, viewIdx) {
        var nodes = optionNodes(view);
        Array.prototype.forEach.call(nodes, function (node, optIdx) {
            node.querySelector('input').addEventListener('change', function () {
                if (state.locked || viewIdx !== state.index) { return; }
                state.answers[viewIdx] = optIdx;
                markSelected(view, optIdx);
                setButton(text('quiz_submit', 'Submit Answer'), false);
            });
        });
    });

    actionBtn.addEventListener('click', function () {
        var view = views[state.index];
        if (!state.locked) {
            if (state.answers[state.index] === null) { return; }
            markEvaluated(view, state.answers[state.index]);
            state.locked = true;
            setButton(lastLabel(), false);
            var explanation = view.querySelector('.explanation-card');
            if (explanation && explanation.style.display === 'block') {
                try { explanation.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } catch (e) { /* yoksay */ }
            }
            return;
        }
        if (state.index < total - 1) {
            state.locked = false;
            showQuestion(state.index + 1);
            setButton(text('quiz_submit', 'Submit Answer'), true);
            scrollToTop();
        } else {
            showResults();
            scrollToTop();
        }
    });

    function restart() {
        state.index = 0; state.locked = false; state.finished = false;
        for (var k = 0; k < total; k++) { state.answers[k] = null; clearMarks(views[k]); }
        resultsEl.style.setProperty('display', 'none', 'important');
        resultsEl.classList.remove('perfect', 'good', 'fail');
        progressBox.style.display = '';
        formEl.style.display = '';
        showQuestion(0);
        setButton(text('quiz_submit', 'Submit Answer'), true);
        scrollToTop();
    }
    restartBtn.addEventListener('click', restart);

    // --- Dil değişince ilerlemeyi koru ---------------------------------------
    function saveState() {
        try {
            sessionStorage.setItem(STORE_KEY, JSON.stringify({
                total: total, index: state.index, answers: state.answers,
                locked: state.locked, finished: state.finished
            }));
        } catch (e) { /* depolama kapalı olabilir */ }
    }
    document.addEventListener('codelucid:beforelangchange', saveState);

    function restoreState() {
        var raw = null, saved;
        try { raw = sessionStorage.getItem(STORE_KEY); sessionStorage.removeItem(STORE_KEY); } catch (e) { return false; }
        if (!raw) { return false; }
        try { saved = JSON.parse(raw); } catch (e2) { return false; }
        if (!saved || saved.total !== total || !saved.answers || saved.answers.length !== total) { return false; }

        state.answers = saved.answers;
        var k;
        for (k = 0; k < total; k++) {
            if (k < saved.index || (k === saved.index && saved.locked) || saved.finished) {
                if (state.answers[k] !== null) { markEvaluated(views[k], state.answers[k]); }
            }
        }
        state.locked = !!saved.locked;
        showQuestion(Math.min(saved.index, total - 1));
        if (saved.finished) { showResults(); return true; }
        if (state.locked) {
            setButton(lastLabel(), false);
        } else if (state.answers[state.index] !== null) {
            markSelected(views[state.index], state.answers[state.index]);
            setButton(text('quiz_submit', 'Submit Answer'), false);
        }
        return true;
    }

    // --- Başlangıç -----------------------------------------------------------
    document.getElementById('totalCountLabel').textContent = total;
    setButton(text('quiz_submit', 'Submit Answer'), true);
    syncProgress();
    restoreState();
})();
