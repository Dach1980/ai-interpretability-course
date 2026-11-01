# Спецификация образовательной программы AI Interpretability

**Подзаголовок:** From Explainable AI to Mechanistic Interpretability  
**Статус:** проект для содержательного утверждения  
**Основной язык:** русский  
**Формат:** самостоятельное обучение + лабораторные работы + исследовательские проекты

---

## 1. Назначение и образовательная цель

Курс формирует системное понимание того, как исследовать, объяснять и проверять поведение моделей машинного обучения и больших языковых моделей. Он соединяет классический Explainable AI (XAI), интерпретируемое машинное обучение, причинный анализ, объяснение глубоких нейросетей, Mechanistic Interpretability и AI Safety.

Главный результат — способность не только применять готовые библиотеки, но и:
- формулировать корректный вопрос к модели;
- выбирать метод объяснения с учётом типа данных, модели и задачи;
- понимать математические и алгоритмические предпосылки метода;
- реализовывать базовые методы и проверять реализацию;
- оценивать faithfulness, robustness, stability и ограничения объяснения;
- анализировать внутренние представления Transformer;
- ставить причинные эксперименты над активациями;
- критически читать исследовательские статьи и воспроизводить опубликованные результаты.

Курс не обещает «прочитать мысли» модели. Любая интерпретация рассматривается как проверяемая гипотеза, зависящая от метода, модели, данных и экспериментального дизайна.

## 2. Принципы проектирования

1. **Prerequisite-first:** новые методы не вводятся до объяснения необходимых математических, статистических и программных понятий.
2. **Theory → derivation → implementation → experiment → critique:** каждый метод проходит полный учебный цикл.
3. **Model-agnostic и model-specific методы не смешиваются:** явно объясняется, к какому классу методов относится техника.
4. **Correlation ≠ causation:** важность признака, внимание или линейная декодируемость сами по себе не доказывают причинное использование информации.
5. **Reproducibility:** каждый эксперимент сохраняет конфигурацию, версии, seed, датасет, метрики и артефакты.
6. **Scientific skepticism:** рассматриваются отрицательные результаты, контрпримеры, sanity checks и альтернативные объяснения.
7. **Progressive compute:** сначала небольшие модели и учебные датасеты; крупные локальные модели используются только там, где они действительно необходимы.

## 3. Входные требования и диагностический маршрут

### 3.1. Для начала курса

Обязательных предварительных знаний в XAI, нейронных сетях и механистической интерпретируемости нет. Нужны:
- уверенная работа с компьютером и файлами;
- базовая арифметика и школьная алгебра;
- готовность изучать Python и математику;
- чтение технических материалов со словарём.

### 3.2. Для продвинутых модулей

| Область | Необходимый уровень |
|---|---|
| Python | функции, классы на базовом уровне, коллекции, исключения, виртуальные окружения |
| NumPy/PyTorch | массивы/тензоры, broadcasting, autograd, обучение и inference |
| Линейная алгебра | векторы, матрицы, базисы, собственные значения, SVD |
| Математический анализ | производные, частные производные, градиент, цепное правило, Taylor expansion |
| Вероятность и статистика | распределения, условная вероятность, оценивание, доверительные интервалы, гипотезы |
| ML/DL | train/validation/test, loss, optimization, overfitting, embeddings, backpropagation |
| Transformer | tokenization, attention, residual stream, MLP, hidden states |

### 3.3. Входная диагностика

Вводный диагностический тест не должен блокировать обучение. Он определяет рекомендуемую точку входа:
- маршрут A — полный путь с нуля;
- маршрут B — ускоренное прохождение Python/математики;
- маршрут C — вход в XAI при подтверждённой базе ML;
- маршрут D — вход в Mechanistic Interpretability после проверки DL и Transformer.

Для каждого ускоренного маршрута обязательны контрольные задания на подтверждение компетенций.

---

## 4. Архитектура программы

Предлагается пять последовательных этапов. Нумерация ниже — рабочая, окончательная детализация может добавить уроки внутри блоков.

# Этап 0. Научная и вычислительная грамотность

### Модуль 0. Введение в исследование интерпретируемости
**Темы:** что такое AI/ML/DL; понятия interpretability, explainability, transparency, accountability; различие глобального и локального объяснения; post-hoc и intrinsically interpretable models; model-agnostic и model-specific; XAI vs Mechanistic Interpretability; типы исследовательских вопросов; ограничения объяснений.

**Предпосылки:** отсутствуют.  
**Результат:** обучающийся различает классы задач и умеет сформулировать вопрос, на который метод объяснения может ответить.  
**Практика:** классификация реальных утверждений об объяснимости; разбор случаев, где объяснение не является доказательством.

### Модуль 1. Инструментарий исследователя
**Темы:** терминал; Git/GitHub; структура проекта; Python environment; Jupyter; VS Code; pip; requirements/lock files; воспроизводимость; логирование; seeds; CPU/GPU; основы Linux/Windows CLI.

**Предпосылки:** базовая работа с ПК.  
**Результат:** создано воспроизводимое окружение курса, студент умеет запускать ноутбуки и фиксировать версии.  
**Практика:** репозиторий лабораторной работы с README и конфигурацией.

# Этап I. Фундамент

### Модуль 2. Python для научных вычислений
**Темы:** типы данных, выражения, условия, циклы, функции, области видимости, модули, пакеты, исключения, файлы, итераторы, генераторы, comprehensions, классы, typing, тестирование, отладка, профилирование.

**Предпосылки:** модуль 1.  
**Результат:** самостоятельные небольшие программы и тестируемые экспериментальные скрипты.  
**Практика:** обработка CSV/JSON, расчёт метрик, визуализация, pytest.

### Модуль 3. NumPy, pandas и визуализация данных
**Темы:** ndarray, shape/dtype, индексация, broadcasting, векторизация, матричные операции, DataFrame, пропуски, группировки, Matplotlib, распределения и диагностические графики.

**Предпосылки:** модуль 2.  
**Результат:** обработка табличных данных и визуальная проверка результатов эксперимента.  
**Практика:** исследовательский анализ небольшого датасета.

### Модуль 4. Математика I: алгебра и функции
**Темы:** множества, числа, степени и логарифмы, функции и графики, суммы, произведения, системы уравнений, экспонента, sigmoid, softmax, нормы и расстояния.

**Предпосылки:** школьная алгебра.  
**Результат:** чтение математической записи ML-алгоритмов.

### Модуль 5. Математика II: линейная алгебра
**Темы:** скаляры, векторы, матрицы, тензоры; линейные комбинации; линейная независимость; базис и размерность; скалярное произведение; матричное умножение; ранг; проекции; собственные значения и векторы; ортогональность; SVD; PCA.

**Предпосылки:** модуль 4.  
**Результат:** понимание геометрии векторных представлений и матричных преобразований.  
**Практика:** PCA и анализ геометрии embeddings.

### Модуль 6. Математика III: анализ и оптимизация
**Темы:** предел и непрерывность на интуитивном уровне; производная; частная производная; градиент; Jacobian; chain rule; directional derivative; Taylor expansion; Hessian; gradient descent; learning rate; вычислительный граф.

**Предпосылки:** модули 4–5.  
**Результат:** понимание backpropagation, градиентных объяснений и якобианных методов.  
**Практика:** численное и аналитическое дифференцирование функций.

### Модуль 7. Математика IV: вероятность и статистика
**Темы:** случайные события и величины; условная вероятность; Bayes; основные распределения; ожидание и дисперсия; выборка; оценивание; доверительные интервалы; проверка гипотез; bootstrap; корреляция; множественные сравнения; энтропия, cross-entropy и KL divergence.

**Предпосылки:** модуль 4.  
**Результат:** корректная интерпретация статистических результатов и неопределённости.  
**Практика:** bootstrap-интервалы и сравнение экспериментальных групп.

### Модуль 8. Основы машинного обучения
**Темы:** постановка задачи; признаки и целевая переменная; supervised/unsupervised learning; регрессия и классификация; train/validation/test; cross-validation; leakage; bias-variance; overfitting; regularization; метрики; калибровка; class imbalance; baseline.

**Предпосылки:** модули 2–7.  
**Результат:** обучение и оценка базовых ML-моделей без утечки данных.  
**Практика:** baseline-модель, анализ ошибок и отчёт о качестве.

### Модуль 9. Глубокое обучение и PyTorch
**Темы:** нейрон как вычислительный элемент; MLP; activation functions; loss functions; forward pass; backpropagation; optimizers; batching; initialization; normalization; dropout; GPU; tensors; autograd; training loop; checkpoints.

**Предпосылки:** модули 5–8.  
**Результат:** самостоятельная реализация и обучение небольшой нейронной сети.  
**Практика:** MLP на табличном/простом учебном датасете, анализ градиентов.

### Модуль 10. Научный эксперимент и чтение статей
**Темы:** исследовательский вопрос; гипотеза; operationalization; контрольные группы; ablation; baseline; effect size; статистическая значимость и практическая значимость; репликация; reproducibility; citation management; структура научной статьи; критическое чтение.

**Предпосылки:** модули 1–9.  
**Результат:** протокол эксперимента и критический разбор научной публикации.  
**Практика:** воспроизведение небольшого опубликованного результата.

# Этап II. Классический Explainable AI

### Модуль 11. Интерпретируемые модели
**Темы:** линейная и логистическая регрессия; регуляризация; GLM; GAM; деревья решений; rule lists; Explainable Boosting Machines; prototype-based models; ограничения прозрачности.

**Предпосылки:** модуль 8.  
**Результат:** умение отличать прозрачную модель от post-hoc объяснения.  
**Практика:** сравнение прозрачной модели с black-box baseline.

### Модуль 12. Таксономия XAI и feature importance
**Темы:** локальные/глобальные объяснения; feature attribution; perturbation; permutation importance; drop-column importance; impurity importance; conditional vs marginal importance; коррелированные признаки.

**Предпосылки:** модули 8, 10–11.  
**Результат:** выбор метода importance с пониманием его предпосылок.  
**Практика:** сравнение нескольких оценок важности признаков.

### Модуль 13. PDP, ICE, ALE и взаимодействия признаков
**Темы:** partial dependence; individual conditional expectation; accumulated local effects; feature interaction; Friedman H-statistic; extrapolation; correlated features; визуальная диагностика.

**Предпосылки:** модули 7–8, 12.  
**Результат:** анализ зависимости предсказания от признаков и взаимодействий.  
**Практика:** сравнение PDP/ICE/ALE на коррелированных данных.

### Модуль 14. LIME и локальные суррогатные модели
**Темы:** локальная аппроксимация; perturbation distribution; sampling; kernel weighting; sparse surrogate; fidelity; instability; выбор окрестности.

**Предпосылки:** модули 5, 8, 12.  
**Результат:** реализация и критическая оценка локального суррогатного объяснения.  
**Практика:** объяснение отдельных предсказаний и тест стабильности.

### Модуль 15. SHAP и семейство Shapley-based методов
**Темы:** cooperative game theory; Shapley values; axioms; KernelSHAP; TreeSHAP; DeepSHAP; background dataset; feature dependence; masking; computational complexity; global aggregation; interaction values.

**Предпосылки:** модули 7–8, 12–14.  
**Результат:** понимание, что именно измеряет SHAP и при каких предпосылках.  
**Практика:** сравнение SHAP/LIME/permutation importance и анализ чувствительности к background data.

### Модуль 16. Anchors, правила и контрфактические объяснения
**Темы:** sufficient conditions; rule-based explanations; Anchors; counterfactuals; actionable recourse; plausibility; proximity; sparsity; diversity; feasibility; causal vs non-causal counterfactuals.

**Предпосылки:** модули 7–8, 11–15.  
**Результат:** построение и оценка правил и контрфактических примеров.  
**Практика:** поиск допустимых контрфактических изменений.

### Модуль 17. Причинный анализ и Causal ML
**Темы:** correlation vs causation; DAG; confounding; interventions; do-operator; potential outcomes; propensity score; matching; instrumental variables; difference-in-differences; causal forests; heterogeneous treatment effects; double/debiased ML; assumptions and identification.

**Предпосылки:** модуль 7 и основы регрессии.  
**Результат:** понимание границ причинных утверждений и основных методов оценки эффектов.  
**Практика:** DAG, оценка эффекта вмешательства и анализ чувствительности.

### Модуль 18. Оценка качества XAI
**Темы:** fidelity/faithfulness; infidelity; sensitivity; stability; robustness; completeness; comprehensiveness; sufficiency; sanity checks; randomization tests; ROAR/ROAD; human-grounded evaluation; metric gaming; explanation attacks.

**Предпосылки:** модули 10–17.  
**Результат:** протокол оценки объяснений, не сводящийся к красивой визуализации.  
**Практика:** adversarial и sanity-check тестирование LIME/SHAP/gradient explanations.

# Этап III. Объяснение глубоких нейросетей и мультимодальных моделей

### Модуль 19. CNN и визуальная интерпретируемость
**Темы:** convolution; receptive field; feature maps; pooling; filters; activation maximization; occlusion; saliency maps; CAM; Grad-CAM; Grad-CAM++; SmoothGrad; Integrated Gradients for images; network dissection.

**Предпосылки:** модуль 9 и основы анализа.  
**Результат:** визуальная диагностика CNN с проверкой корректности объяснений.  
**Практика:** сравнение CAM и градиентных карт на небольшой CNN.

### Модуль 20. Градиентные и propagation-based методы
**Темы:** input gradients; saliency; gradient×input; Integrated Gradients; axioms; DeepLIFT; Layer-wise Relevance Propagation; relevance conservation; baseline choice; saturation; implementation invariance; Captum.

**Предпосылки:** модули 6, 9, 18.  
**Результат:** математическое понимание градиентных и propagation-based атрибуций.  
**Практика:** реализация и сравнение методов на одной модели.

### Модуль 21. Concept-based explanations
**Темы:** concepts vs features; TCAV; concept activation vectors; concept bottleneck models; concept embedding models; prototypes; concept completeness; concept leakage; concept quality.

**Предпосылки:** модули 9, 18–20.  
**Результат:** объяснения через семантические концепты и понимание их ограничений.  
**Практика:** обучить/исследовать concept bottleneck model.

### Модуль 22. Embeddings и представления в NLP
**Темы:** tokenization; vocabulary; token/position embeddings; contextual embeddings; cosine similarity; representation geometry; probing classifiers; selectivity; control tasks; embedding spaces; representation similarity.

**Предпосылки:** модули 5, 7–9.  
**Результат:** анализ векторных представлений текста и ограничений probing.  
**Практика:** сравнение представлений слоёв небольшой языковой модели.

### Модуль 23. Основы Transformer
**Темы:** tokenization; embedding; positional information; self-attention; Q/K/V; scaled dot-product; multi-head attention; MLP/FFN; residual connections; LayerNorm/RMSNorm; logits; autoregressive generation; KV cache; decoder-only architecture.

**Предпосылки:** модули 5–7, 9, 22.  
**Результат:** способность вручную проследить вычисления небольшого Transformer block.  
**Практика:** forward pass GPT-2 small и визуализация attention/hidden states.

### Модуль 24. Объяснение Transformer и LLM методами XAI
**Темы:** attention weights and limitations; attention rollout/flow; gradient×attention; token attribution; input perturbation; occlusion; logit attribution; prompt sensitivity; embedding analysis; explanation of tool-use traces; multimodal attribution overview.

**Предпосылки:** модули 18, 20, 22–23.  
**Результат:** сравнение внешних объяснений LLM и понимание того, почему attention weights не равны объяснению.  
**Практика:** атрибуция токенов для небольших языковых моделей.

# Этап IV. Mechanistic Interpretability

### Модуль 25. Введение в Mechanistic Interpretability
**Темы:** behavioral vs mechanistic explanations; levels of analysis; reverse engineering; circuits; features; neurons; superposition; polysemanticity; interpretability hypotheses; model organisms; limits of current methods.

**Предпосылки:** модули 5–7, 9, 22–24.  
**Результат:** формулировка проверяемых гипотез о внутреннем механизме модели.  
**Практика:** разбор опубликованного case study.

### Модуль 26. Внутренние представления Transformer
**Темы:** residual stream; attention head decomposition; QK circuit; OV circuit; head composition; MLP as key-value memory (как полезная модель, а не универсальный закон); LayerNorm; neuron activations; logit lens; tuned lens; activation statistics.

**Предпосылки:** модули 5–6, 23, 25.  
**Результат:** чтение промежуточных вычислений модели и анализ вклада компонентов.  
**Практика:** TransformerLens на GPT-2 small.

### Модуль 27. Features, superposition и dictionary learning
**Темы:** feature hypothesis; superposition; basis mismatch; polysemantic neurons; sparse coding; dictionary learning; autoencoders; sparse autoencoders; reconstruction vs sparsity; dead latents; feature splitting/merging; feature dashboards.

**Предпосылки:** модули 5, 6, 26.  
**Результат:** понимание проблемы superposition и способов приближённого выделения features.  
**Практика:** обучение небольшого SAE на активациях модели.

### Модуль 28. SAE и современные варианты
**Темы:** encoder/decoder; sparsity penalties; L1; TopK; JumpReLU; Gated SAE; tied/untied weights; transcoder; crosscoder; feature activation; feature visualization; automated labeling; feature quality; causal validation; SAE Lens.

**Предпосылки:** модуль 27.  
**Результат:** обучение, анализ и оценка SAE; понимание компромиссов архитектур.  
**Практика:** сравнение двух SAE-конфигураций на одинаковых активациях.

### Модуль 29. Circuits и алгоритмическая интерпретация
**Темы:** induction heads; name mover/IOI circuits; composition; path-specific computation; circuit discovery; ACDC; EAP; attribution graphs; circuit completeness; redundancy; circuit faithfulness; failure cases.

**Предпосылки:** модули 26–28.  
**Результат:** построение и проверка гипотезы о цепочке компонентов, реализующей поведение.  
**Практика:** воспроизведение известного circuit case study.

### Модуль 30. Причинные вмешательства в активации
**Темы:** ablation; activation patching; path patching; causal tracing; interchange interventions; mediation; corrupted/clean inputs; counterfactual activation; causal scrubbing; Distributed Alignment Search (DAS); ROME как knowledge-editing case study; pitfalls of causal claims.

**Предпосылки:** модули 6–7, 26–29.  
**Результат:** экспериментальная проверка причинной роли компонентов/представлений.  
**Практика:** activation patching на синтетическом или опубликованном task.

### Модуль 31. Probes, lenses, stitching и Patchscopes
**Темы:** linear probes; nonlinear probes; selectivity; control tasks; logit lens; tuned lens; Patchscopes; representation stitching; causal vs correlational probing; out-of-distribution generalization.

**Предпосылки:** модули 22, 26–30.  
**Результат:** понимание того, что можно и нельзя заключить из декодируемости информации.  
**Практика:** сравнение probe и causal intervention на одном феномене.

### Модуль 32. Steering и управление поведением
**Темы:** activation steering; steering vectors; feature interventions; ablation; refusal direction; representation engineering; concept erasure; knowledge editing; ROME/MEMIT; causal efficacy; side effects; evaluation and robustness.

**Предпосылки:** модули 27–31.  
**Результат:** контролируемый эксперимент с изменением поведения модели и измерением побочных эффектов.  
**Практика:** steering на небольшой открытой модели.

# Этап V. AI Safety, оценка и исследовательские направления

### Модуль 33. Interpretability for AI Safety
**Темы:** alignment; threat models; scalable oversight; model evaluations; refusal mechanisms; deception-related hypotheses; unlearning; hazardous knowledge benchmarks; WMDP; RMU; alignment audits; chain-of-thought faithfulness; limits of interpretability as a safety guarantee.

**Предпосылки:** модули 18, 25–32.  
**Результат:** критическая оценка того, какие safety-вопросы интерпретируемость может поддержать, а какие не решает.  
**Практика:** аудит узкой safety-гипотезы с несколькими независимыми тестами.

### Модуль 34. Robustness, adversarial examples и атаки на объяснения
**Темы:** adversarial perturbations; explanation manipulation; spurious correlations; shortcut learning; distribution shift; OOD; explanation invariance; model extraction risks; red teaming explanations; defensive evaluation.

**Предпосылки:** модули 18–21, 24, 33.  
**Результат:** обнаружение хрупких и вводящих в заблуждение объяснений.  
**Практика:** red-team набор тестов для объяснений модели.

### Модуль 35. Developmental Interpretability и динамика обучения
**Темы:** training dynamics; grokking; phase transitions; feature formation; circuits across checkpoints; singular learning theory (вводно); parameter-space views; developmental analysis; limits and open problems.

**Предпосылки:** модули 5–7, 9, 25–30.  
**Результат:** постановка экспериментов по формированию представлений в ходе обучения.  
**Практика:** сравнение checkpoint-ов небольшой модели.

### Модуль 36. Продвинутые методы и исследовательские фронтиры
**Темы:** J-Lens/J++ Lens как исследовательский кейс; Jacobian-based analysis; Jacobian filtering; relevance propagation; representation geometry; multimodal interpretability; vision-language models; attribution graphs; model diffing; open problems and research maps.

**Предпосылки:** модули 6, 20, 25–31.  
**Результат:** критическое чтение новой исследовательской работы и воспроизводимая реализация выбранной идеи.  
**Практика:** репликация выбранного эксперимента с документированием расхождений.  
**Примечание:** конкретные реализации и опубликованные метрики рассматриваются как результаты определённого протокола, а не как универсальная точность метода.

### Модуль 37. Итоговый исследовательский проект
**Темы:** выбор вопроса; literature review; preregistration/protocol; baseline; implementation; ablations; evaluation; uncertainty; limitations; reproducibility package; technical report; oral defense.

**Предпосылки:** этапы I–V; допускается проект в одной выбранной специализации.  
**Результат:** самостоятельная исследовательская работа с кодом, данными (если лицензия позволяет), конфигурацией, метриками и критическим отчётом.

---

## 5. Карта математических и технических зависимостей

| Понятие | Где впервые изучается | Где применяется |
|---|---|---|
| Векторы, матрицы, нормы, проекции | Модуль 5 | PCA, embeddings, attention, SAE, circuits |
| Производная, chain rule, градиент | Модуль 6 | backpropagation, saliency, IG, Jacobian, patching |
| Jacobian и Hessian | Модуль 6 | градиентные методы, J-Lens, локальная геометрия |
| Вероятность и условная вероятность | Модуль 7 | ML, uncertainty, causal inference, LLM |
| Энтропия и KL divergence | Модуль 7 | loss, distillation, representation distributions |
| Статистическое оценивание и bootstrap | Модуль 7 | сравнение объяснений, robustness, safety evaluations |
| Оптимизация | Модули 6 и 9 | обучение сетей, SAE |
| Causal DAG и interventions | Модуль 17 | counterfactuals, activation patching, safety experiments |
| Тензоры и autograd | Модуль 9 | Captum, TransformerLens, SAE Lens |
| Transformer QK/OV и residual stream | Модуль 23 | mechanistic interpretability |
| Sparse coding и dictionary learning | Модуль 27 | SAE, transcoder, crosscoder |
| Экспериментальный дизайн | Модуль 10 | все исследовательские модули |

**Правило:** если в уроке появляется новый математический аппарат, в начале урока должен быть отдельный prerequisite-раздел с объяснением, обозначениями, интуицией и небольшими примерами.

## 6. Единый стандарт каждого урока

Каждый полноценный урок должен включать:

1. Название, номер, уровень, оценку времени и необходимые знания.
2. Измеримые learning outcomes.
3. Терминологический словарь: оригинальный термин, перевод, определение и контекст.
4. Развёрнутую теорию с интуитивными примерами.
5. Математический вывод: обозначения, формулы, объяснение каждой операции и допущений.
6. Алгоритм метода в виде последовательности шагов или псевдокода.
7. Подробный Python-код: что делает каждая существенная строка, оператор, функция и библиотека.
8. Практический эксперимент: модель, данные, конфигурация, baseline и метрики.
9. Анализ результатов и визуализации.
10. Ограничения, типичные ошибки, failure cases и альтернативные интерпретации.
11. Практическое задание с критериями проверки.
12. Контрольные вопросы с ответами/разбором в отдельном разделе.
13. Список первоисточников и дополнительных материалов.

Краткий конспект или пересказ статьи не считается полноценным уроком.

## 7. Сквозные лабораторные проекты

1. **XAI Benchmark:** одна модель и один датасет; сравнение permutation importance, LIME, SHAP, Anchors; стабильность и стоимость вычислений.
2. **Explanation Reliability:** sanity checks, randomization, perturbation, robustness и faithfulness.
3. **Vision Interpretability:** CNN, Grad-CAM, Integrated Gradients, occlusion и concept-based explanations.
4. **Transformer Representation Explorer:** анализ hidden states, embeddings, residual stream и logit lens.
5. **Sparse Feature Lab:** извлечение активаций, обучение SAE, анализ латентов и причинная проверка features.
6. **Circuit Reconstruction:** воспроизведение небольшого circuit case study, activation patching и ablation.
7. **Safety Audit:** конкретная threat model, заранее сформулированные гипотезы, несколько методов проверки и анализ ограничений.
8. **Research Replication:** репликация выбранной статьи, фиксация расхождений и публикация reproducibility package.

## 8. Рекомендуемый вычислительный стек

### Базовый
- Python 3.x, Jupyter, NumPy, pandas, Matplotlib, scikit-learn.
- Git, pytest, virtual environments.

### Deep Learning и XAI
- PyTorch, Hugging Face Transformers, Captum.
- SHAP, LIME, Alibi (по мере необходимости).

### Mechanistic Interpretability
- TransformerLens, SAELens, Neuronpedia.
- Небольшие открытые модели и доступные активации/датасеты.

### Экспериментальная дисциплина
- JSON/YAML-конфигурации, фиксированные seeds, логирование.
- W&B или MLflow — факультативно; локальный логгер должен оставаться доступной альтернативой.

Выбор конкретных версий библиотек фиксируется в каждом лабораторном окружении. API быстро меняются, поэтому учебные материалы должны указывать проверенные версии.

## 9. Вычислительная стратегия

- Сначала CPU и малые табличные/синтетические наборы.
- Затем небольшие CNN и языковые модели.
- Для mechanistic interpretability предпочтительны модели, для которых существуют понятные учебные материалы и доступные активации.
- Не считать, что локальная модель с большим числом параметров автоматически лучше для исследования.
- Разделять VRAM, RAM, контекст, размер batch и стоимость хранения активаций.
- Для каждого эксперимента указывать минимальную конфигурацию и альтернативу Colab/облачному GPU, если это уместно.
- Не загружать большие модели, пока эксперимент не требует их масштаба.

## 10. Оценивание и критерии завершения

Рекомендуемая система:
- диагностические вопросы — без блокировки;
- упражнения после уроков — проверка понимания;
- лабораторные — воспроизводимый код и отчёт;
- контрольные точки — объяснение выбора метода и его ограничений;
- итоговый проект — исследовательский отчёт и репликация.

Успешное завершение темы означает, что обучающийся может:
1. объяснить метод своими словами;
2. вывести или интерпретировать его ключевые формулы;
3. реализовать или корректно применить метод;
4. проверить качество результата;
5. привести как минимум два ограничения или failure cases;
6. объяснить, какие выводы из эксперимента делать нельзя.

## 11. Основная библиография и источники

Список является стартовым; точные издания, DOI, версии и ссылки фиксируются в библиографическом реестре курса.

### Учебники и фундамент
- Deisenroth, Faisal, Ong — *Mathematics for Machine Learning*: https://mml-book.github.io/
- Goodfellow, Bengio, Courville — *Deep Learning*: https://www.deeplearningbook.org/
- Murphy — *Probabilistic Machine Learning*: https://probml.github.io/pml-book/
- Bishop — *Pattern Recognition and Machine Learning*.
- James et al. — *An Introduction to Statistical Learning*: https://www.statlearning.com/
- VanderPlas — *Python Data Science Handbook*: https://jakevdp.github.io/PythonDataScienceHandbook/

### Classical XAI
- Ribeiro, Singh, Guestrin (2016) — “Why Should I Trust You?” Explaining the Predictions of Any Classifier (LIME): https://doi.org/10.1145/2939672.2939778
- Lundberg & Lee (2017) — “A Unified Approach to Interpreting Model Predictions” (SHAP): https://arxiv.org/abs/1705.07874
- Ribeiro, Singh, Guestrin (2018) — “Anchors: High-Precision Model-Agnostic Explanations”: https://ojs.aaai.org/index.php/AAAI/article/view/11491
- Apley & Zhu (2020) — “Visualizing the Effects of Predictor Variables in Black Box Supervised Learning Models” (ALE): https://doi.org/10.1111/rssb.12377
- Molnar — *Interpretable Machine Learning*: https://christophm.github.io/interpretable-ml-book/
- Sundararajan, Taly, Yan (2017) — “Axiomatic Attribution for Deep Networks” (Integrated Gradients): https://arxiv.org/abs/1703.01365
- Shrikumar et al. (2017) — “Learning Important Features Through Propagating Activation Differences” (DeepLIFT): https://arxiv.org/abs/1704.02685
- Bach et al. (2015) — “On Pixel-Wise Explanations for Non-Linear Classifier Decisions by Layer-Wise Relevance Propagation”: https://doi.org/10.1371/journal.pone.0130140
- Adebayo et al. (2018) — “Sanity Checks for Saliency Maps”: https://arxiv.org/abs/1810.03292
- Jacovi & Goldberg (2020) — “Towards Faithfully Interpretable NLP Systems”: https://arxiv.org/abs/2004.03685

### Causality
- Pearl — *Causality*.
- Hernán & Robins — *Causal Inference: What If*: https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/
- Peters, Janzing, Schölkopf — *Elements of Causal Inference*: https://mitpress.mit.edu/9780262037310/elements-of-causal-inference/

### Deep Learning and Transformers
- Vaswani et al. (2017) — “Attention Is All You Need”: https://arxiv.org/abs/1706.03762
- Elhage et al. — *A Mathematical Framework for Transformer Circuits*: https://transformer-circuits.pub/2021/framework/index.html
- Olah et al. — *Zoom In: An Introduction to Circuits*: https://distill.pub/2020/circuits/zoom-in/
- Nanda — *A Comprehensive Mechanistic Interpretability Explainer*: https://www.neelnanda.io/mechanistic-interpretability
- TransformerLens documentation: https://transformerlensorg.github.io/TransformerLens/
- Hugging Face Transformers: https://huggingface.co/docs/transformers/

### Mechanistic Interpretability and SAE
- Elhage et al. (2022) — “Toy Models of Superposition”: https://transformer-circuits.pub/2022/toy_model/index.html
- Cunningham et al. (2023) — “Sparse Autoencoders Find Highly Interpretable Features in Language Models”: https://arxiv.org/abs/2309.08600
- Bricken et al. (2023) — “Towards Monosemanticity: Decomposing Language Models With Dictionary Learning”: https://transformer-circuits.pub/2023/monosemantic-features/index.html
- Templeton et al. (2024) — “Scaling and Evaluating Sparse Autoencoders”: https://arxiv.org/abs/2406.04093
- Anthropic interpretability research: https://www.anthropic.com/research
- Neuronpedia: https://neuronpedia.org/
- SAELens: https://github.com/jbloomaus/SAELens

### AI Safety and evaluation
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- Model evaluation and interpretability research from Anthropic: https://www.anthropic.com/research
- UK AI Safety Institute publications: https://www.aisi.gov.uk/

### Research methodology
- Pineau et al. (2021) — “Improving Reproducibility in Machine Learning Research”: https://www.jmlr.org/papers/v22/20-303.html
- Kapoor & Narayanan (2023) — “Leakage and the Reproducibility Crisis in ML-based Science”: https://arxiv.org/abs/2207.07048

## 12. Важные оговорки и решения, требующие утверждения

1. **Объём:** 38 модулей — верхнеуровневая карта, а не 38 коротких уроков. Каждый модуль может содержать несколько полноценных уроков.
2. **Математический маршрут:** часть математики изучается до ML, часть повторяется в контексте конкретного метода.
3. **Causal ML:** сохраняется как отдельная ветвь, потому что причинная интерпретация и post-hoc feature attribution отвечают на разные вопросы.
4. **LLM interpretability:** attention-based XAI рассматривается отдельно от mechanistic interpretability.
5. **J-Lens/J++ Lens:** включается как advanced research case study после математического блока о Jacobian и методов attribution/propagation; выводы статьи проверяются независимо.
6. **AI Safety:** курс рассматривает интерпретируемость как один из инструментов исследования и аудита, а не как достаточную гарантию безопасности.
7. **Публикация:** до размещения материалов определить лицензию, правила использования чужих иллюстраций, датасетов, кода и статей.

## 13. Критерий готовности к написанию уроков

До начала серийной подготовки уроков необходимо:
- утвердить последовательность модулей и глубину математической части;
- утвердить шаблон урока;
- определить минимальный стек и проверенные версии;
- подготовить карту prerequisites для каждого урока;
- выбрать первые учебные модели и датасеты;
- согласовать правила лабораторных работ, тестирования и публикации результатов.

После этого можно подготовить пилотный урок и одну лабораторную работу, провести внутреннюю проверку качества, а затем масштабировать производство материалов.
