'use strict';

const checklist = document.querySelector('.hotel-check');
const steps = [...checklist.querySelectorAll('input[type="checkbox"]')];
const actions = checklist.querySelector('.check-actions');
const count = actions.querySelector('[data-count]');

function updateCount() {
  const checked = steps.filter(step => step.checked).length;
  count.textContent = count.dataset.count
    .replace('{checked}', checked)
    .replace('{total}', steps.length);
}

checklist.addEventListener('change', updateCount);
actions.querySelector('[data-clear]').addEventListener('click', () => {
  steps.forEach(step => { step.checked = false; });
  updateCount();
});
actions.querySelector('[data-print]').addEventListener('click', () => window.print());
updateCount();
actions.hidden = false;
