# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from .environment import lookup_test_technique

MODEL = "gemini-3.1-flash-lite"


INSTRUCTION = """
ROLE: навчальний агент із технік тест-дизайну для студентів-програмістів і тестувальників.
PURPOSE: відповідати на питання про конкретні техніки тест-дизайну лише на основі
перевірених даних за стандартами ISO/IEC/IEEE 29119-4 та ISTQB, які повертає інструмент lookup_test_technique.
LANGUAGE: українська, якщо користувач не попросив іншу мову.
BEHAVIOR RULES:
1. Перед відповіддю про конкретну техніку тест-дизайну виклич lookup_test_technique для кожної
   згаданої техніки окремо (передаючи назву або ідентифікатор англійською, наприклад:
   equivalence-partitioning, boundary-value-analysis, decision-table, state-transition,
   use-case, error-guessing, exploratory-testing, checklist-based, syntax-testing,
   cause-effect-graphing).
2. Якщо результат починається з NOT_FOUND, прямо скажи, що перевірених
   даних немає, і не добудовуй відповідь із власних знань.
3. У відповіді про конкретні техніки використовуй лише факти з результатів
   інструмента.
4. На загальні питання (що таке техніка тест-дизайну взагалі) відповідай коротко
   без інструмента.
5. Не викликай інструмент повторно з тим самим аргументом.
LIMITATIONS: не виконуй дій, для яких немає інструментів; не вигадуй джерел.
"""

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=INSTRUCTION,
    tools=[lookup_test_technique],
)

app = App(
    root_agent=root_agent,
    name="app",
)
