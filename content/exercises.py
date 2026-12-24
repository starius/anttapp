"""Additional meaning-to-code and bounded completion tasks.

Answers are authored explicitly. No claim of checking arbitrary AnTT terms is made.
"""
def attach(chapters, T):
    lessons = {l['id']: l for c in chapters for l in c['lessons']}
    for l in lessons.values():
        l['exercises'] = [dict(id='read', kind='choice', direction='interpret', question=l['question'], options=l['options'], correct=l['correct'], hints=l['hints'])]
    def R(id, en, ru, rows, hint_en, hint_ru):
        options = [dict(text=T(code, code), feedback=T(why_en, why_ru)) for code, why_en, why_ru in rows]
        lessons[id]['exercises'].append(dict(id='choose-code', kind='code-choice', direction='compose', question=T(en, ru), options=options, correct=0,
            hints=[T(hint_en, hint_ru), options[0]['feedback'], T('Use this form.\n'+rows[0][0], 'Подходит такая запись.\n'+rows[0][0])]))
    def F(id, en, ru, template, answer, hint_en, hint_ru, why_en, why_ru, palette=()):
        lessons[id]['exercises'].append(dict(id='fill', kind='fill', direction='complete', question=T(en, ru), template=template, accepted=[answer], palette=list(palette),
            feedback=T(why_en, why_ru), incorrect=T('Check the role of the blank. '+hint_en, 'Проверьте роль пропуска. '+hint_ru),
            hints=[T(hint_en, hint_ru), T(why_en, why_ru), T('Fill the blank with '+answer+'.', 'Впишите в пропуск '+answer+'.')]))

    R('ensures','Choose a postcondition saying that the returned value is exactly two greater than n.','Выберите постусловие, по которому результат ровно на два больше n.',[
        ('ensures { result ≡ n + 2 }','The equality states the requested relationship on return.','Равенство задаёт требуемую связь при возврате.'),
        ('ensures { result ≡ n }','This returns n itself and omits the added two.','Здесь результат равен самому n, без добавления двух.'),
        ('ensures { n ≡ result + 2 }','This puts n two above the result, reversing the requested relationship.','Здесь n на два больше результата, то есть связь обращена.')],
        'Put the returned value on one side and n plus two on the other.','С одной стороны поставьте результат, с другой — n плюс два.')
    R('requires','Choose the clause restricting calls to natural inputs n strictly below 6.','Выберите условие, ограничивающее вызовы натуральными входами n строго меньше 6.',[
        ('requires { n < 6 }','requires supplies the input restriction, and < excludes six.','requires задаёт ограничение входа, а < исключает шесть.'),
        ('ensures { n < 6 }','ensures is a return guarantee, while the requested clause is an input precondition.','ensures — гарантия при возврате, а требуется предусловие на вход.'),
        ('requires { n ≤ 6 }','This includes n = 6, which the request excludes.','Здесь допускается n = 6, а в задании оно исключено.')],
        'Identify both the kind of clause and whether the endpoint is included.','Определите и вид условия, и включена ли граница.')
    R('two-parts','For inputs x at most 7, promise that a successful return is x + 3. Choose the two clauses.','Для входов x не больше 7 обещается результат x + 3 при успешном возврате. Выберите два условия.',[
        ('requires { x ≤ 7 }\nensures { result ≡ x + 3 }','The first clause restricts inputs. The second states the requested result.','Первое условие ограничивает входы. Второе задаёт нужный результат.'),
        ('requires { x < 7 }\nensures { result ≡ x + 3 }','This excludes seven even though “at most seven” includes it.','Здесь исключена семёрка, хотя «не больше семи» её включает.'),
        ('requires { result ≡ x + 3 }\nensures { x ≤ 7 }','The result condition has been placed among the input assumptions.','Условие результата ошибочно помещено среди предположений на вход.')],
        'Read the requested input restriction first, then the return promise.','Сначала прочитайте требуемое ограничение входа, затем обещание при возврате.')
    R('first-review','Restrict a promise to x < 9. For covered calls, promise result = x + 4 on return. Which contract states exactly that restriction?','Ограничьте обещание входами x < 9. Для таких вызовов при возврате обещается result = x + 4. Какой контракт задаёт именно это ограничение?',[
        ('requires { x < 9 }\nensures { result ≡ x + 4 }','The precondition restricts the promise to the requested inputs.','Предусловие ограничивает обещание нужными входами.'),
        ('ensures { result ≡ x + 4 }','This omits the requested precondition.','Здесь пропущено требуемое предусловие.'),
        ('requires { x < 4 }\nensures { result ≡ x + 9 }','Both the input bound and the promised result differ from the request.','И граница входа, и обещанный результат отличаются от задания.')],
        'An uncovered input does not need a fabricated error guarantee. State the requested precondition.','Для неохваченного входа не нужно придумывать гарантию ошибки. Запишите нужное предусловие.')
    R('function-type','Choose a signature for a function named count that takes a natural number and returns a natural number.','Выберите сигнатуру функции count, принимающей натуральное число и возвращающей натуральное число.',[
        ('count : ℕ → ℕ','The name precedes the colon, followed by the input and output types.','Имя стоит перед двоеточием, затем идут типы входа и выхода.'),
        ('count : ℕ','This describes a natural-number value, without a function input.','Это натуральное значение без входа функции.'),
        ('ℕ : count → ℕ','The function name and its type have been exchanged.','Имя функции и её тип поменялись местами.')],
        'Use a colon after the name and an arrow between input and output.','После имени нужно двоеточие, между входом и выходом — стрелка.')
    R('application','State that applying f to 4 gives 9.','Запишите, что применение f к 4 даёт 9.',[
        ('f 4 ≡ 9','f 4 is the call. Its value is compared with nine.','f 4 — вызов. Его значение сравнивается с девятью.'),
        ('f 9 ≡ 4','This exchanges the supplied input and the claimed output.','Здесь вход и заявленный выход поменялись местами.'),
        ('f ≡ 4 + 9','This compares the function itself with a numerical sum.','Здесь сама функция сравнивается с числовой суммой.')],
        'Write the function and its input together before stating the equality.','Сначала запишите вместе функцию и вход, затем равенство.')
    R('two-inputs','Call combine with first argument 5 and second argument 2.','Вызовите combine с первым аргументом 5 и вторым 2.',[
        ('combine 5 2','Arguments follow the function in the requested order.','Аргументы идут после функции в требуемом порядке.'),
        ('combine 2 5','This reverses the order.','Здесь порядок обращён.'),
        ('combine (5 + 2)','This supplies one argument, the sum, instead of two arguments.','Здесь передан один аргумент — сумма — вместо двух.')],
        'Keep two argument positions separate.','Сохраните две отдельные позиции аргументов.')
    R('grouping','Apply h to the result of k 7. Choose the call.','Примените h к результату k 7. Выберите вызов.',[
        ('h (k 7)','The grouped call k 7 supplies one value to h.','Сгруппированный вызов k 7 передаёт одно значение функции h.'),
        ('h k 7','This supplies k and 7 as separate arguments to h.','Здесь k и 7 передаются h как отдельные аргументы.'),
        ('k (h 7)','This makes k the outer function, reversing the requested nesting.','Здесь внешняя функция — k, то есть вложенность обращена.')],
        'The requested outer function is h. Its single argument is a complete call.','Требуемая внешняя функция — h. Её единственный аргумент — целый вызов.')
    R('signature-reading','Name a natural-number input limit in a function signature. The function also returns a natural number.','Назовите натуральный вход limit в сигнатуре функции, также возвращающей натуральное число.',[
        ('f : (limit : ℕ) → ℕ','The binder introduces limit with type ℕ.','Связывание вводит limit типа ℕ.'),
        ('limit : f → ℕ','This gives limit a type involving f instead of naming f’s input.','Здесь limit приписан тип с f, вместо именования входа f.'),
        ('f : (ℕ : limit) → ℕ','The name and type inside the binder are reversed.','Имя и тип внутри связывания обращены.')],
        'Inside a binder, put the input name before its type.','Внутри связывания имя входа ставится перед его типом.')
    R('every','Say that every natural input k is at most k + 2.','Утвердите, что каждый натуральный вход k не больше k + 2.',[
        ('(k : ℕ) → k ≤ k + 2','The arrow gives the claim for every supplied k.','Стрелка даёт утверждение для каждого переданного k.'),
        ('(k : ℕ) → k + 2 ≤ k','This reverses the numerical relationship.','Здесь числовое отношение обращено.'),
        ('k : ℕ → ℕ','This assigns a function type to k and states no comparison.','Здесь k получает тип функции, а сравнения нет.')],
        'Introduce an arbitrary k, then write the requested comparison.','Введите произвольное k, затем запишите нужное сравнение.')
    R('evidence','Name an available fact h that the natural number n is below 12.','Назовите h доступный факт, что натуральное число n меньше 12.',[
        ('h : n < 12','The type of h expresses the given fact about n.','Тип h выражает данный факт об n.'),
        ('h : ℕ','This supplies a number rather than evidence for the comparison.','Здесь предоставлено число вместо свидетельства сравнения.'),
        ('n : h < 12','This changes which name is the number and which names its evidence.','Здесь перепутаны имя числа и имя его свидетельства.')],
        'The expression after h’s colon should be the given claim.','После двоеточия у h должно стоять данное утверждение.')
    R('implies','State “if n is below 4, then n is below 9”.','Запишите «если n меньше 4, то n меньше 9».',[
        ('n < 4 → n < 9','The premise precedes the arrow and the conclusion follows it.','Посылка стоит перед стрелкой, а вывод — после неё.'),
        ('n < 9 → n < 4','This claims the converse.','Это обратное утверждение.'),
        ('n < 4 ≡ n < 9','This uses equality instead of the requested implication.','Здесь равенство вместо нужной импликации.')],
        'Keep the “if” part on the input side of the arrow.','Сохраните часть «если» со входной стороны стрелки.')
    R('chain','For any a and b, assuming a < b and b < 20, conclude a < 20.','Для любых a и b при предположениях a < b и b < 20 получите a < 20.',[
        ('(a b : ℕ) → a < b → b < 20 → a < 20','Both assumptions appear before the final conclusion.','Оба предположения стоят перед итоговым выводом.'),
        ('(a b : ℕ) → a < 20 → a < b → b < 20','This requests a < 20 as an assumption and ends with a different conclusion.','Здесь a < 20 запрошено как предположение, а в конце стоит другой вывод.'),
        ('(a b : ℕ) → a < b → a < 20','This omits the upper bound on b.','Здесь пропущена верхняя граница для b.')],
        'Read the final expression first to identify the requested goal, then check its inputs.','Найдите нужную цель в последнем выражении, затем проверьте её входы.')
    R('dependence','For every n below 7, promise n + 2 below 9. Keep the restriction as an assumption.','Для каждого n меньше 7 обещайте n + 2 меньше 9. Сохраните ограничение как предположение.',[
        ('(n : ℕ) → n < 7 → n + 2 < 9','The fact about n is supplied before the conclusion about n + 2.','Факт об n предоставляется перед выводом об n + 2.'),
        ('(n : ℕ) → n + 2 < 9 → n < 7','This asks for the intended conclusion first.','Здесь сначала запрошен задуманный вывод.'),
        ('(n : ℕ) → n + 2 < 9','This drops the restriction on the inputs.','Здесь потеряно ограничение входов.')],
        'First receive n, then the fact restricting that same n.','Сначала получите n, затем факт, ограничивающий именно это n.')
    R('goal','Choose a goal display with a natural n, the given fact n < 3, and the requested conclusion n < 7.','Выберите вывод цели с натуральным n, данным фактом n < 3 и требуемым выводом n < 7.',[
        ('n : ℕ\nh : n < 3\n⊢ n < 7','The given fact is in the context. The requested claim follows ⊢.','Данный факт находится в контексте. Требуемое утверждение стоит после ⊢.'),
        ('n : ℕ\nh : n < 7\n⊢ n < 3','This exchanges the given fact and the requested conclusion.','Здесь данный факт и требуемый вывод поменялись местами.'),
        ('n : ℕ\nh : n < 3\ng : n < 7','This lists both facts as given and displays no requested goal.','Здесь оба факта перечислены как данные, а требуемая цель не показана.')],
        'Use ⊢ to mark the boundary between given information and the goal.','Используйте ⊢ как границу между данной информацией и целью.')
    R('both','Require result to be at least 2 and at most 9. Both bounds must hold.','Потребуйте, чтобы result был не меньше 2 и не больше 9. Нужны обе границы.',[
        ('(2 ≤ result) × (result ≤ 9)','The product combines evidence of both requested comparisons.','Произведение объединяет свидетельства обоих сравнений.'),
        ('2 ≤ result → result ≤ 9','This is conditional and does not itself supply the lower bound.','Это условное утверждение, которое само не предоставляет нижнюю границу.'),
        ('(result ≤ 2) × (9 ≤ result)','Both bounds have been reversed.','Обе границы обращены.')],
        'Use the construction for two facts together.','Используйте конструкцию для двух фактов вместе.')
    R('either','Allow the result to equal 2 or 5, carrying evidence for the chosen side.','Разрешите результат, равный 2 или 5, со свидетельством выбранной стороны.',[
        ('(result ≡ 2) ⊎ (result ≡ 5)','The sum allows either equality with its side.','Сумма допускает любое из равенств с выбранной стороной.'),
        ('(result ≡ 2) × (result ≡ 5)','This requires both unequal numerical values at once.','Здесь одновременно требуются два разных числовых значения.'),
        ('result ≡ 2 → result ≡ 5','This is an implication between equalities, not the requested alternative.','Это импликация между равенствами вместо нужной альтернативы.')],
        'An alternative needs one side, rather than evidence for both sides.','Для альтернативы нужна одна сторона со свидетельством.')
    R('witness','Package a natural index i together with evidence that i is below 8.','Упакуйте натуральный индекс i вместе со свидетельством, что i меньше 8.',[
        ('(i : ℕ) × (i < 8)','The package keeps the chosen index and evidence about it.','Пара сохраняет выбранный индекс и свидетельство о нём.'),
        ('(i : ℕ) → i < 8','This requests a claim for every natural input.','Это требует утверждения для каждого натурального входа.'),
        ('ℕ → ℕ','This is an ordinary natural-number function type.','Это обычный тип функции над натуральными числами.')],
        'The witness is data that must be retained in the result.','Свидетель — данные, которые должны сохраниться в результате.')
    R('order','Choose one fixed witness m first. Require that the same m exceed every natural n. This is deliberately stronger than choosing m separately for each n.','Сначала выберите одного фиксированного свидетеля m. Потребуйте, чтобы одно и то же m превышало каждое натуральное n. Это намеренно сильнее отдельного выбора m для каждого n.',[
        ('(m : ℕ) × ((n : ℕ) → n < m)','The witness comes first and is shared by all n. No natural m actually meets this demand.','Свидетель стоит первым и общий для всех n. На самом деле ни одно натуральное m не удовлетворяет этому требованию.'),
        ('(n : ℕ) → (m : ℕ) × (n < m)','This allows a new m after each n.','Здесь после каждого n можно выбрать новое m.'),
        ('(m : ℕ) × ((n : ℕ) → m < n)','This reverses the requested comparison.','Здесь нужное сравнение обращено.')],
        'The fixed witness must be outside the part taking each n. Reading a statement does not assert that it has a proof.','Фиксированный свидетель должен находиться снаружи части, принимающей каждое n. Чтение утверждения ещё не означает, что у него есть доказательство.')
    R('not','State that result differs from 3.','Запишите, что result отличается от 3.',[
        ('result ≢ 3','The inequality rules out equality with three.','Неравенство исключает равенство трём.'),
        ('result ≡ 3','This requires exactly the value to be excluded.','Здесь требуется именно исключаемое значение.'),
        ('result < 3','This excludes all larger values too, which is stronger than merely differing.','Это также исключает все большие значения и сильнее простого отличия.')],
        'Distinguish “different” from “smaller”.','Различайте «отличается» и «меньше».')
    R('iff','Access is allowed exactly when a token is valid. Use the predicates Allowed and Valid.','Доступ разрешён в точности тогда, когда токен действителен. Используйте предикаты Allowed и Valid.',[
        ('Allowed token ↔ Valid token','Equivalence provides both directions of “exactly when”.','Эквивалентность даёт оба направления «в точности тогда, когда».'),
        ('Allowed token → Valid token','This states only that allowed access requires a valid token.','Здесь сказано только, что разрешённый доступ требует действительного токена.'),
        ('Valid token → Allowed token','This supplies only the other direction.','Здесь дано только другое направление.')],
        '“Exactly when” needs two implications.','Для «в точности тогда, когда» нужны две импликации.')
    R('list-type','Choose a declaration for a list named counts whose elements are natural numbers.','Выберите объявление списка counts, элементы которого — натуральные числа.',[
        ('counts : List ℕ','List is applied to the element type.','List применяется к типу элементов.'),
        ('counts : ℕ','This declares one natural number.','Это объявление одного натурального числа.'),
        ('counts : ℕ → ℕ','This declares a function between natural numbers.','Это объявление функции между натуральными числами.')],
        'Specify the type of the whole collection.','Задайте тип всей коллекции.')
    R('length','State that a list named items has exactly four entries, without constraining their values.','Укажите, что у списка items ровно четыре элемента, не ограничивая их значения.',[
        ('length items ≡ 4','Only the number of entries is specified.','Задано только количество элементов.'),
        ('items ≡ [ 4 ]','This specifies a one-element list containing four.','Здесь задан одноэлементный список с четвёркой.'),
        ('items ≡ [ 0, 0, 0, 0 ]','This also fixes every element to zero.','Здесь дополнительно каждый элемент фиксируется равным нулю.')],
        'Apply the counting function to the list.','Примените к списку функцию подсчёта.')
    R('option','Using std.Option, choose a present answer containing zero.','Используя std.Option, выберите присутствующий ответ со значением ноль.',[
        ('some 0','some wraps the present value zero.','some упаковывает присутствующее значение ноль.'),
        ('none','This is absence of an answer.','Это отсутствие ответа.'),
        ('some 1','This is present, but it contains one.','Значение присутствует, но это единица.')],
        'Presence is independent of whether the number is zero.','Присутствие не зависит от того, равно ли число нулю.')
    R('lookup','Using native.List and std.Option, say that position 2 of items contains 6.','Используя native.List и std.Option, запишите, что в позиции 2 списка items находится 6.',[
        ('get_elem? items 2 ≡ some 6','The index is the second argument. The wrapped result is six.','Индекс — второй аргумент. Упакованный результат — шесть.'),
        ('get_elem? items 6 ≡ some 2','The index and element value have been exchanged.','Индекс и значение элемента поменялись местами.'),
        ('get_elem? items 2 ≡ none','This says no element was found at the position.','Здесь сказано, что в этой позиции элемент не найден.')],
        'Keep the position separate from the value found there.','Разделяйте позицию и найденное в ней значение.')
    R('append','Append a single 6 after all entries of xs.','Добавьте одну шестёрку после всех элементов xs.',[
        ('xs ++ [ 6 ]','The old entries precede the one-element right list.','Старые элементы стоят перед одноэлементным правым списком.'),
        ('[ 6 ] ++ xs','This places six at the beginning.','Здесь шестёрка ставится в начало.'),
        ('xs ++ [ 6, 6 ]','This appends two entries.','Здесь добавляются два элемента.')],
        'The list to be added at the end belongs on the right.','Список, добавляемый в конец, должен стоять справа.')
    R('bool','State that the Boolean less-than test for a and b returns false.','Укажите, что логическая проверка «a меньше b» возвращает false.',[
        ('ltb a b ≡ false','The equality specifies the Boolean outcome of this test.','Равенство задаёт логический результат этой проверки.'),
        ('ltb a b ≡ true','This requests the opposite outcome.','Это противоположный результат.'),
        ('a ≡ b','Equal numbers are one possible reason for a false test, but this says more.','Равенство чисел — лишь одна из причин ложной проверки, а здесь утверждается больше.')],
        'Name the computation and compare its result with the requested Boolean.','Назовите вычисление и сравните его результат с нужным логическим значением.')
    R('cond','Choose a when flag is true and b when flag is false.','Выберите a при flag, равном true, и b при false.',[
        ('cond flag a b','The true-case value comes before the false-case value.','Значение для true стоит перед значением для false.'),
        ('cond flag b a','The two branches have been exchanged.','Две ветки поменялись местами.'),
        ('cond true a b','This ignores flag and always selects a.','Здесь flag игнорируется и всегда выбирается a.')],
        'Keep condition, true-case value, and false-case value in that order.','Сохраните порядок — условие, значение для true, значение для false.')
    R('larger','Choose a definition of smaller that returns the smaller input, using ltb and cond.','Выберите определение smaller, возвращающее меньший вход с помощью ltb и cond.',[
        ('smaller x y = cond (ltb x y) x y','When x is smaller, it selects x. Otherwise it selects y.','Когда x меньше, выбирается x. Иначе выбирается y.'),
        ('smaller x y = cond (ltb x y) y x','This selects the larger input.','Так выбирается больший вход.'),
        ('smaller x y = x','This ignores y, so it can choose a larger x.','Здесь y игнорируется и может быть выбрано большее x.')],
        'Follow both comparison outcomes before choosing a definition.','Проследите оба исхода сравнения, прежде чем выбирать определение.')
    R('predicate','Define Small n to mean n is at most 12, including 12.','Определите Small n как «n не больше 12», включая 12.',[
        ('Small n = n ≤ 12','The inclusive comparison gives the requested bound.','Нестрогое сравнение задаёт нужную границу.'),
        ('Small n = n < 12','This excludes the endpoint twelve.','Здесь исключена граница двенадцать.'),
        ('Small n = 12 ≤ n','This requires n to be at least twelve.','Здесь n должно быть не меньше двенадцати.')],
        'Translate the written requirement, not the suggestive predicate name.','Переводите сформулированное требование, а не подсказку в имени предиката.')
    R('lambda','Write a function expression that adds its input n to itself.','Запишите выражение функции, складывающей вход n с самим собой.',[
        ('λ n. n + n','Both occurrences refer to the supplied n.','Оба вхождения относятся к переданному n.'),
        ('λ n. n + 1','This adds one instead.','Здесь прибавляется единица.'),
        ('λ n. 2','This always returns two and ignores n.','Здесь всегда возвращается два, а n игнорируется.')],
        'Use the bound input in both positions of the addition.','Используйте связанный вход в обеих позициях сложения.')
    R('clauses','Which defining equation returns the first list element?','Какое правило определения возвращает первый элемент списка?',[
        ('headOrZero (x ∷ xs) = x','The pattern names the first element x.','Образец называет первый элемент x.'),
        ('headOrZero (x ∷ xs) = 0','This ignores the first element.','Здесь первый элемент игнорируется.'),
        ('headOrZero (x ∷ xs) = length xs','This counts the remaining elements instead of returning the head.','Здесь считается остаток вместо возврата первого элемента.')],
        'Identify which pattern variable is an element and which is a list.','Определите, какая переменная образца — элемент, а какая — список.')
    R('recursive-count','Each list entry contributes two points, regardless of its value. Choose the defining equation for score.','Каждый элемент списка даёт два балла независимо от значения. Выберите правило определения score.',[
        ('score (x ∷ xs) = 2 + score xs','Add two for the current entry and continue on the tail.','Добавляем два за текущий элемент и продолжаем с остатком.'),
        ('score (x ∷ xs) = x + score xs','This adds the element’s value instead of a fixed two.','Здесь прибавляется значение элемента вместо фиксированных двух.'),
        ('score (x ∷ xs) = score xs','This ignores the contribution of the current entry.','Здесь пропущен вклад текущего элемента.')],
        'Separate the head’s contribution from the recursive result on the tail.','Разделите вклад первого элемента и результат рекурсии для остатка.')
    R('recursive-property','Choose a defining equation requiring every entry to be at most limit, including equality.','Выберите правило определения, по которому каждый элемент не больше limit. Равенство допускается.',[
        ('AtMost limit (x ∷ xs) = (x ≤ limit) × AtMost limit xs','Both the head and the tail must meet the inclusive bound.','И первый элемент, и остаток должны удовлетворять нестрогой границе.'),
        ('AtMost limit (x ∷ xs) = (x < limit) × AtMost limit xs','This rejects entries equal to limit.','Так отклоняются элементы, равные limit.'),
        ('AtMost limit (x ∷ xs) = (x ≤ limit) ⊎ AtMost limit xs','One side alone would suffice, so some entries could escape the check.','Достаточно было бы одной стороны, поэтому часть элементов могла бы избежать проверки.')],
        'Check the head with the requested comparison and require the tail’s property too.','Проверьте первый элемент нужным сравнением и потребуйте также свойство остатка.')
    R('recursive-filter','Keep entries at least limit. Which expression should precede ++ keep limit xs?','Сохраняйте элементы не меньше limit. Какое выражение должно стоять перед ++ keep limit xs?',[
        ('cond (ltb x limit) [] [ x ]','An entry below the bound is discarded. The false branch keeps entries at least the bound.','Элемент меньше границы отбрасывается. Ветка false сохраняет элементы не меньше границы.'),
        ('cond (ltb x limit) [ x ] []','This keeps the entries below limit.','Так сохраняются элементы меньше limit.'),
        ('cond (ltb x limit) [] []','This discards entries in both cases.','Так элементы отбрасываются в обоих случаях.')],
        'A true less-than test is exactly the case that should be discarded here.','Истинная проверка «меньше» здесь как раз должна приводить к отбрасыванию.')
    R('record','A record has natural fields lower and upper. Choose an evidence field requiring lower to be at most upper.','В записи есть натуральные поля lower и upper. Выберите поле-свидетельство, требующее lower не больше upper.',[
        ('ordered : lower ≤ upper','The field’s type is the requested ordering claim.','Тип поля — нужное утверждение о порядке.'),
        ('ordered : ℕ','This holds a number and supplies no ordering evidence.','Здесь хранится число без свидетельства порядка.'),
        ('ordered : upper < lower','This requires the opposite strict ordering.','Здесь требуется противоположный строгий порядок.')],
        'An evidence field’s type must express the property to maintain.','Тип поля-свидетельства должен выражать сохраняемое свойство.')
    R('tuple','For p : ℕ × ℕ × ℕ, select the third natural-number component.','Для p : ℕ × ℕ × ℕ выберите третью натуральную компоненту.',[
        ('p.2','Flat triple positions are numbered zero, one, two.','Позиции плоской тройки нумеруются нулём, единицей и двойкой.'),
        ('p.3','A triple has no fourth component.','У тройки нет четвёртой компоненты.'),
        ('p.1','This selects the second component.','Так выбирается вторая компонента.')],
        'Begin counting projections at zero.','Начинайте отсчёт проекций с нуля.')
    R('now','For ys: &[u8], require at least two bytes in the accessed contents.','Для ys: &[u8] потребуйте хотя бы два байта в доступном содержимом.',[
        ('requires { 2 ≤ length ys.now }','The condition compares two with the length of the referenced contents.','Условие сравнивает два с длиной содержимого по ссылке.'),
        ('requires { length ys.now ≤ 2 }','This imposes an upper bound instead of the requested lower bound.','Здесь верхняя граница вместо требуемой нижней.'),
        ('requires { 2 ≤ ys.now }','ys.now is a list here. The comparison needs its length.','Здесь ys.now — список. Для сравнения нужна его длина.')],
        'First access the contents with .now, then count them with length.','Сначала обратитесь к содержимому через .now, затем посчитайте элементы с помощью length.')
    R('old-new','For a mutable list, promise to insert value at the beginning and preserve the old entries afterward.','Для изменяемого списка пообещайте вставить value в начало и сохранить старые элементы после него.',[
        ('ensures { self.new ≡ [ value ] ++ self.old }','The one-element list precedes the old contents in the final list.','В итоговом списке одноэлементный список стоит перед старым содержимым.'),
        ('ensures { self.new ≡ self.old ++ [ value ] }','This appends at the end.','Это добавление в конец.'),
        ('ensures { self.old ≡ [ value ] ++ self.new }','This describes the old contents using the new contents in the wrong direction.','Здесь старое содержимое описывается через новое в неверном направлении.')],
        'Write the final contents on the left and build the requested list on the right.','Слева запишите итоговое содержимое, справа постройте требуемый список.')
    R('model','For a shared reference tree whose model is Set, state that key belongs to its set.','Для общей ссылки tree с моделью Set запишите, что key принадлежит её множеству.',[
        ('tree.now.has key ≡ true','has tests membership of the supplied key in the model.','has проверяет принадлежность переданного ключа в модели.'),
        ('tree.now.size ≡ key','This compares a size field with the key’s numerical value.','Здесь поле размера сравнивается с числовым значением ключа.'),
        ('tree.now.has key ≡ false','This asserts absence.','Это утверждение об отсутствии.')],
        'Choose the model field for membership, then state the Boolean outcome.','Выберите поле модели для принадлежности и задайте логический результат.')
    R('invariant','State that no position at or before cursor contains key. Include cursor itself.','Запишите, что ни одна позиция до cursor включительно не содержит key. Включите саму cursor.',[
        ('(j : ℕ) → j ≤ cursor → get_elem? xs j ≢ Some key','The inclusive condition covers cursor along with earlier positions.','Нестрогое условие охватывает cursor вместе с предыдущими позициями.'),
        ('(j : ℕ) → j < cursor → get_elem? xs j ≢ Some key','This omits cursor itself.','Здесь сама cursor исключена.'),
        ('(j : ℕ) → cursor ≤ j → get_elem? xs j ≢ Some key','This covers cursor and later positions instead.','Здесь охвачены cursor и последующие позиции.')],
        'Keep the quantified index on the left of the inclusive comparison.','Сохраните рассматриваемый индекс слева от нестрогого сравнения.')
    R('implicit','Choose a signature where the type A is supplied explicitly, followed by an explicit value of A, returning A.','Выберите сигнатуру с явно передаваемым типом A, затем явным значением A и выходом A.',[
        ('f : (A : Type 0) → A → A','Parentheses mark the requested explicit type input.','Круглые скобки обозначают нужный явный вход-тип.'),
        ('f : {A : Type 0} → A → A','The braces make the type input implicit.','Фигурные скобки делают вход-тип неявным.'),
        ('f : A → A','This excerpt does not introduce the requested input A.','Этот фрагмент не вводит требуемый вход A.')],
        'Explicit and implicit binders use different delimiters.','У явных и неявных связываний разные скобки.')
    R('module','Choose a module parameter hf giving a bound below 20 for every output of f.','Выберите параметр модуля hf, дающий границу меньше 20 для каждого выхода f.',[
        ('hf : (n : ℕ) → f n < 20','The bound concerns f n for every n.','Граница относится к f n для каждого n.'),
        ('hf : f 3 < 20','This covers only the one input three.','Здесь охвачен только один вход — три.'),
        ('hf : (n : ℕ) → n < 20','This bounds n itself, rather than the output f n.','Здесь ограничено само n вместо выхода f n.')],
        'Check both the universal binder and the expression being bounded.','Проверьте и общее связывание, и ограничиваемое выражение.')
    R('instance','Choose an instance binder asking the checker to find a Laws A structure automatically.','Выберите связывание-экземпляр, запрашивающее автоматический поиск структуры Laws A.',[
        ('⦃laws : Laws A⦄','Double braces request instance search.','Двойные скобки запрашивают поиск экземпляра.'),
        ('{laws : Laws A}','These are ordinary implicit braces, not instance-search braces.','Это обычные неявные скобки, без запроса поиска экземпляра.'),
        ('(laws : Laws A)','This makes the structure an explicit input.','Так структура становится явным входом.')],
        'Look for the double-brace notation introduced in this lesson.','Найдите запись с двойными скобками из этого урока.')
    R('imports','Import native.List.length under the local name size_of.','Импортируйте native.List.length под местным именем size_of.',[
        ('from native.List use length as size_of','The source name comes before as, and the local alias follows it.','Исходное имя стоит перед as, а местный псевдоним — после него.'),
        ('from native.List use size_of as length','This reverses the source and alias names.','Здесь исходное имя и псевдоним обращены.'),
        ('from native.Bool use length as size_of','This requests the name from the Boolean module instead.','Здесь имя запрашивается из модуля логических значений.')],
        'Separate the source module, source name, and local spelling.','Разделите исходный модуль, исходное имя и местное написание.')
    R('axioms','Declare an assumption without proof that all externalValue outputs are below 12.','Объявите без доказательства предположение, что все выходы externalValue меньше 12.',[
        ('axiom externalBound : (n : ℕ) → externalValue n < 12','axiom marks the claim as admitted without a proof, subject to project permissions.','axiom отмечает утверждение как принятое без доказательства при разрешении проекта.'),
        ('externalBound : (n : ℕ) → externalValue n < 12','This is only a signature. It does not declare a permitted axiom.','Это только сигнатура, не объявление разрешённой аксиомы.'),
        ('axiom externalBound : (n : ℕ) → n < 12','This assumes a bound on every natural input itself, a different claim.','Здесь предполагается граница для каждого натурального входа, то есть другое утверждение.')],
        'The status of the claim and its exact type both matter.','Важны и статус утверждения, и его точный тип.')
    R('weak-sort','Choose a postcondition that permits any sorted output without requiring preservation of the input elements.','Выберите постусловие, допускающее любой упорядоченный выход без требования сохранить входные элементы.',[
        ('ensures { Sorted result }','This constrains only the output’s order.','Это ограничивает только порядок выхода.'),
        ('ensures { result ≡ input }','This fixes the whole output to the input.','Так весь выход фиксируется равным входу.'),
        ('ensures { Sorted input }','This states a property of the input, not the requested output.','Здесь свойство входа вместо требуемого свойства выхода.')],
        'Choose only the output-order requirement.','Выберите только требование о порядке выхода.')
    R('permutation','Require preservation of every input element with its number of occurrences, without an ordering requirement.','Потребуйте сохранения каждого входного элемента с числом его вхождений, без требования порядка.',[
        ('Perm input result','Permutation preserves contents with multiplicity while allowing reordering.','Перестановка сохраняет содержимое с числом повторов, разрешая менять порядок.'),
        ('Sorted result','Ordering alone does not preserve contents.','Один порядок не сохраняет содержимое.'),
        ('result ≡ input','This also fixes every position, which is stronger than requested.','Это дополнительно фиксирует все позиции и сильнее требования.')],
        'Preserving counts of elements allows their positions to change.','Сохранение числа вхождений допускает изменение позиций.')
    R('vacuity','Choose a precondition allowing exactly the natural inputs 0, 1, 2 and 3.','Выберите предусловие, допускающее в точности натуральные входы 0, 1, 2 и 3.',[
        ('requires { n ≤ 3 }','On naturals, the inclusive upper bound allows exactly those four inputs.','Для натуральных чисел нестрогая верхняя граница допускает ровно эти четыре входа.'),
        ('requires { n < 0 }','This allows no natural inputs.','Это не допускает ни одного натурального входа.'),
        ('requires { 3 < n }','This excludes the requested inputs and allows larger ones.','Это исключает нужные входы и допускает большие.')],
        'Check the allowed inputs themselves, including zero and the endpoint.','Проверьте сами допустимые входы, включая ноль и границу.')
    R('termination','For a pure Rattle function, select the attribute adding the documented no-panic and termination guarantee.','Для чистой функции Rattle выберите атрибут, добавляющий оговорённую гарантию отсутствия паники и завершения.',[
        ('#[total]','This attribute adds totality under the toolchain’s documented conditions.','Этот атрибут добавляет тотальность при оговорённых условиях инструментария.'),
        ('ensures { result ≡ x }','This states a result on return, without adding termination.','Это задаёт результат при возврате, без добавления завершения.'),
        ('requires { x < 10 }','This restricts inputs and adds no termination guarantee.','Это ограничивает входы, не добавляя гарантию завершения.')],
        'A result equation and an input restriction have different roles from the totality attribute.','У равенства результата и ограничения входа иные роли, чем у атрибута тотальности.')
    R('boundary','Promise Correct behavior for each host, launch and executable when Ready host launch holds. Choose the conditional claim.','Для данных host, launch и executable обещайте поведение Correct при выполненном Ready host launch. Выберите условное утверждение.',[
        ('Ready host launch → Correct host launch executable','The environmental condition is supplied before the behavior guarantee.','Условие окружения предоставляется перед гарантией поведения.'),
        ('Correct host launch executable → Ready host launch','This infers environmental readiness from correctness instead.','Здесь из корректности выводится готовность окружения.'),
        ('Ready host launch × Correct host launch executable','This supplies both claims together, instead of taking readiness as an assumption.','Здесь оба утверждения предоставляются вместе вместо принятия готовности как предположения.')],
        'Keep the environment requirement in the premise.','Сохраните требование окружения в посылке.')
    R('project-max','Choose a postcondition saying result is one of a and b and is no greater than either. This describes their minimum.','Выберите постусловие, по которому result — одно из a и b и не больше каждого из них. Так описывается их минимум.',[
        ('ensures { (result ≤ a) × (result ≤ b) × ((result ≡ a) ⊎ (result ≡ b)) }','The two bounds and the alternative jointly specify the smaller input.','Две границы и альтернатива вместе задают меньший вход.'),
        ('ensures { (a ≤ result) × (b ≤ result) × ((result ≡ a) ⊎ (result ≡ b)) }','These bounds specify the maximum.','Такие границы задают максимум.'),
        ('ensures { (result ≤ a) × (result ≤ b) }','This also permits an unrelated lower value, so it omits the “one of the inputs” requirement.','Так допускается и постороннее меньшее значение, поэтому потеряно требование «один из входов».')],
        'Keep both bounds and the requirement that the value is an actual input.','Сохраните обе границы и требование, что значение взято из входов.')
    R('project-adds','The inserted key is known to be absent before insertion. Require Adds and an exact increase of size by one. Choose the combined postcondition.','Известно, что до вставки ключ отсутствует. Потребуйте Adds и точное увеличение size на один. Выберите объединённое постусловие.',[
        ('Adds key before after × (after.size ≡ before.size + 1)','This retains membership behavior and adds the size equation.','Здесь сохранено поведение принадлежности и добавлено равенство для размера.'),
        ('Adds key before after','The size requirement is still missing.','Требование к размеру всё ещё отсутствует.'),
        ('Adds key before after × (after.size ≡ before.size)','This keeps size unchanged.','Здесь размер остаётся неизменным.')],
        'A requirement omitted by Adds needs an additional stated condition.','Требование, отсутствующее в Adds, нуждается в дополнительном явном условии.')
    R('project-search','Add the missing failure guarantee. If result is None, no index in xs returns Some key.','Добавьте недостающую гарантию неуспеха. Если result равно None, ни один индекс xs не даёт Some key.',[
        ('result ≡ None → (i : ℕ) → get_elem? xs i ≢ Some key','The failure condition triggers the universal absence claim.','Условие неуспеха даёт общее утверждение об отсутствии.'),
        ('(i : ℕ) → get_elem? xs i ≢ Some key → result ≡ None','This would force failure from a single index that is not a hit.','Это заставляло бы возвращать неуспех из-за одного индекса, не являющегося совпадением.'),
        ('(i : ℕ) → result ≡ Some i → get_elem? xs i ≡ Some key','This is only a success guarantee again.','Это снова только гарантия успеха.')],
        'Put the None case before the universal statement about all positions.','Поставьте случай None перед общим утверждением обо всех позициях.')
    R('project-search-miss','Now write the success guarantee. Every returned index i must refer to key in xs.','Теперь запишите гарантию успеха. Каждый возвращённый индекс i должен указывать на key в xs.',[
        ('(i : ℕ) → result ≡ Some i → get_elem? xs i ≡ Some key','The returned-index condition leads to a lookup hit.','Условие возвращённого индекса ведёт к совпадению при поиске.'),
        ('(i : ℕ) → result ≡ Some i → get_elem? xs i ≢ Some key','This rules out the very hit that success is supposed to guarantee.','Это исключает именно то совпадение, которое должен гарантировать успех.'),
        ('result ≡ None → (i : ℕ) → get_elem? xs i ≢ Some key','This is only a failure guarantee.','Это только гарантия неуспеха.')],
        'Use the successful result as the premise of the lookup equality.','Используйте успешный результат как посылку равенства при поиске.')
    R('project-span','Strengthen Span to require positive width, excluding equal endpoints. Choose the evidence field.','Усильте Span до положительной ширины, исключив равные границы. Выберите поле-свидетельство.',[
        ('ordered : lo < hi','Strict order excludes equal endpoints.','Строгий порядок исключает равные границы.'),
        ('ordered : lo ≤ hi','This still allows zero width.','Так всё ещё допускается нулевая ширина.'),
        ('ordered : hi < lo','This reverses the endpoints.','Здесь границы обращены.')],
        'Positive width needs a strict comparison in the original direction.','Для положительной ширины нужно строгое сравнение в исходном направлении.')
    R('project-final','For xs: &[u8], accept any input list, including empty, and promise its length as the returned value. Choose the contract excerpt.','Для xs: &[u8] допускайте любой список, включая пустой, и обещайте его длину в качестве результата. Выберите фрагмент контракта.',[
        ('ensures { result ≡ length xs.now }','This specifies the length without adding a nonempty-input restriction.','Это задаёт длину без добавления ограничения непустоты.'),
        ('requires { 0 < length xs.now }\nensures { result ≡ length xs.now }','This excludes the empty input, which the request includes.','Здесь исключён пустой вход, который требуется допустить.'),
        ('ensures { result ≡ specs.firstOrZero xs.now }','This returns the first element or zero, rather than the number of entries.','Здесь возвращается первый элемент или ноль вместо количества элементов.')],
        'Check both the permitted inputs and the exact result being promised.','Проверьте и допустимые входы, и точный обещанный результат.')

    F('ensures','Complete the name for the returned value.','Впишите имя возвращённого значения.','ensures { ___ ≡ n + 3 }','result','Use the special name used by an ensures clause.','Используйте специальное имя из условия ensures.','result denotes the value produced on successful return.','result обозначает значение, полученное при успешном возврате.')
    F('requires','Fill the keyword introducing an input precondition.','Впишите слово, вводящее предусловие на вход.','___ { x < 8 }','requires','This fact is required before the call.','Этот факт требуется до вызова.','requires states what the caller must establish.','requires задаёт то, что должна установить вызывающая сторона.')
    F('two-parts','Fill the keyword for the return guarantee. The input restriction is already written.','Впишите слово для гарантии при возврате. Ограничение входа уже записано.','requires { x ≤ 6 }\n___ { result ≡ x + 2 }','ensures','The second clause describes the result of a successful return.','Второе условие описывает результат успешного возврата.','ensures introduces the postcondition.','ensures вводит постусловие.')
    F('application','Applying f to 6 should give 11. Fill only the one-digit input argument.','Применение f к 6 должно дать 11. Впишите только однозначный входной аргумент.','f ___ ≡ 11','6','The input follows the function name.','Вход стоит после имени функции.','Six is the supplied input. Eleven is the claimed output.','Шесть — переданный вход. Одиннадцать — заявленный выход.')
    F('signature-reading','The input limit is a natural number. Fill its type using the AnTT symbol.','Вход limit — натуральное число. Впишите его тип знаком AnTT.','f : (limit : ___) → ℕ','ℕ','The blank is a type, not a particular numerical value.','В пропуске нужен тип, а не конкретное числовое значение.','ℕ is the type of natural numbers, including zero.','ℕ — тип натуральных чисел, включая ноль.',('ℕ','→','≡'))
    F('every','Complete the arrow giving the claim for every natural n.','Впишите стрелку, дающую утверждение для каждого натурального n.','(n : ℕ) ___ n ≤ n + 1','→','A universal input is followed by an arrow.','После общего входа стоит стрелка.','The arrow supplies the conclusion for each chosen n.','Стрелка даёт вывод для каждого выбранного n.',('→','≡','≤'))
    F('chain','Assuming a < b and b < 17, finish with the requested conclusion that a is below 17. Write the comparison with spaces.','При a < b и b < 17 завершите запись требуемым выводом «a меньше 17». Запишите сравнение с пробелами.','(a b : ℕ) → a < b → b < 17 → ___','a < 17','The conclusion must name a and the final upper bound.','Вывод должен содержать a и итоговую верхнюю границу.','The final claim is a < 17. The preceding facts remain assumptions.','Итоговое утверждение — a < 17. Предшествующие факты остаются предположениями.')
    F('goal','Fill the separator between the given context and the goal.','Впишите разделитель между данным контекстом и целью.','n : ℕ\nh : n < 3\n___ n < 7','⊢','Gamma names a context. This blank needs the goal separator.','Гамма называет контекст. Здесь нужен разделитель перед целью.','⊢ marks the requested claim following the context.','⊢ отмечает требуемое утверждение после контекста.',('⊢','→','≡'))
    F('both','Both bounds must hold. Fill the symbol combining evidence of both.','Должны выполняться обе границы. Впишите знак, объединяющий свидетельства обеих.','(2 ≤ result) ___ (result ≤ 9)','×','An implication would make the second claim conditional on the first.','Импликация сделала бы второе утверждение условным относительно первого.','The product × requires both components.','Произведение × требует обе компоненты.',('×','→','≡'))
    F('witness','Keep a chosen index i and evidence of its bound in one package. Fill the product symbol.','Сохраните выбранный индекс i и свидетельство его границы в одной паре. Впишите знак произведения.','(i : ℕ) ___ (i < 8)','×','The requested result retains the witness, rather than receiving every possible i.','Результат должен сохранять свидетеля, а не принимать каждое возможное i.','A dependent pair uses × after the witness binder.','В зависимой паре после связывания свидетеля стоит ×.',('×','→','⊎'))
    F('iff','Complete the type of the backward implication of P ↔ Q.','Завершите тип обратной импликации для P ↔ Q.','backward : Q → ___','P','The backward direction starts at Q and ends at the other claim.','Обратное направление начинается с Q и заканчивается другим утверждением.','Equivalence includes Q → P as well as P → Q.','Эквивалентность включает и Q → P, и P → Q.')
    F('option','Using std.Option, fill the constructor for a present answer containing zero.','Используя std.Option, впишите конструктор присутствующего ответа со значением ноль.','answer ≡ ___ 0','some','The constructor is lowercase in std.Option.','В std.Option конструктор пишется со строчной буквы.','some 0 contains zero. none has no wrapped value.','some 0 содержит ноль. У none нет упакованного значения.')
    F('lookup','xs is [ 3, 9, 6 ]. Fill the single-digit index at which the lookup returns nine.','xs равно [ 3, 9, 6 ]. Впишите однозначный индекс, по которому находится девять.','get_elem? xs ___ ≡ some 9','1','Index counting starts at zero.','Индексы отсчитываются от нуля.','Nine is the second entry, at index one.','Девять — второй элемент с индексом один.')
    F('append','Fill the operator joining these lists in order.','Впишите оператор соединения этих списков по порядку.','[ 8 ] ___ [ 9 ]','++','This operation joins lists without adding their numerical entries.','Эта операция соединяет списки, не складывая числовые элементы.','++ produces [ 8, 9 ].','++ даёт [ 8, 9 ].')
    F('bool','The numbers are 8 and 2. Fill the Boolean outcome of the less-than test.','Числа — 8 и 2. Впишите логический результат проверки «меньше».','ltb 8 2 ≡ ___','false','Eight is not below two.','Восемь не меньше двух.','The Boolean outcome is false.','Логический результат — false.')
    F('cond','Choose the Boolean condition that makes this expression select its first candidate, one.','Выберите логическое условие, при котором выражение выберет первый вариант, единицу.','cond ___ 1 4','true','The first candidate is selected by a true condition.','Первый вариант выбирается при истинном условии.','cond true 1 4 evaluates to one.','cond true 1 4 равно единице.')
    F('lambda','Fill the bound input name so this function adds two to its own input.','Впишите имя связанного входа, чтобы функция прибавляла к нему два.','λ count. ___ + 2','count','Use the name introduced before the dot.','Используйте имя, введённое перед точкой.','count refers to the function’s supplied input.','count обозначает переданный функции вход.')
    F('clauses','Fill the empty-list pattern for the zero-result case.','Впишите образец пустого списка для случая с результатом ноль.','firstOrZero ___ = 0','[]','The empty list has its own constructor notation.','У пустого списка есть отдельная запись конструктора.','[] matches an empty list.','[] соответствует пустому списку.')
    F('recursive-count','Complete the recursive call with the remaining list.','Дополните рекурсивный вызов оставшимся списком.','count (x ∷ xs) = suc (count ___)','xs','x is the current element. xs is the remaining list.','x — текущий элемент. xs — оставшийся список.','The recursive call counts xs, then suc adds the head’s position.','Рекурсивный вызов считает xs, затем suc добавляет позицию первого элемента.')
    F('recursive-property','Keep the same bound when checking the tail. Fill its parameter name.','При проверке остатка сохраните ту же границу. Впишите имя её параметра.','Below limit (x ∷ xs) = (x < limit) × Below ___ xs','limit','The tail must use the original limit, not the head’s value.','Остаток должен использовать исходную границу, а не значение первого элемента.','Both the head and tail are checked against limit.','И первый элемент, и остаток проверяются относительно limit.')
    F('recursive-filter','In the below filter, a head failing the test contributes an empty list. Fill that list.','В фильтре below первый элемент, не прошедший проверку, даёт пустой список. Впишите его.','cond (ltb x limit) [ x ] ___ ++ below limit xs','[]','The false branch discards this head while the tail is still processed.','Ветка false отбрасывает первый элемент, а остаток всё равно обрабатывается.','[] adds no element to the recursively filtered tail.','[] не добавляет элемента к рекурсивно отфильтрованному остатку.')
    F('now','For a shared reference bytes: &[u8], fill the field naming its mathematical contents.','Для общей ссылки bytes: &[u8] впишите поле, обозначающее её математическое содержимое.','requires { length bytes.___ ≡ 3 }','now','Apply length to the contents accessed through the reference.','Примените length к содержимому, доступному через ссылку.','bytes.now denotes the list used by this contract.','bytes.now обозначает список, используемый этим контрактом.')
    F('old-new','Fill the field for the final contents when the mutable borrow ends.','Впишите поле итогового содержимого в момент окончания изменяемого заимствования.','ensures { self.___ ≡ self.old ++ [ value ] }','new','The old contents are on the right. The left side must describe the final contents.','Старое содержимое уже справа. Слева должно быть итоговое.','self.new denotes the final mathematical contents.','self.new обозначает итоговое математическое содержимое.')
    F('invariant','Cover only positions strictly before i. Fill the comparison symbol.','Охватите только позиции строго до i. Впишите знак сравнения.','(j : ℕ) → j ___ i → get_elem? xs j ≢ Some key','<','Strictly before excludes i itself.','«Строго до» исключает саму i.','j < i covers the earlier positions.','j < i охватывает предыдущие позиции.',('<','≤','≡'))
    F('axioms','Fill the keyword marking an assumption admitted without a proof.','Впишите слово, отмечающее предположение, принятое без доказательства.','___ externalBound : (n : ℕ) → externalValue n < 12','axiom','This declaration’s status must say that the claim is assumed.','Статус объявления должен указывать, что утверждение принимается как предположение.','axiom explicitly declares that status, subject to project permission.','axiom явно задаёт этот статус при разрешении проекта.')
    F('vacuity','For a natural n, make this strict precondition impossible by filling the smallest natural bound with one digit.','Для натурального n сделайте это строгое предусловие невозможным, вписав наименьшую натуральную границу одной цифрой.','requires { n < ___ }','0','Naturals start at zero.','Натуральные числа начинаются с нуля.','No natural number is strictly below zero.','Ни одно натуральное число не меньше нуля.')
    F('project-adds','Fill the Set field used to test membership.','Впишите поле Set для проверки принадлежности.','after.___ k ≡ (eqb k key || before.has k)','has','The field must accept a key and return a Boolean.','Поле должно принимать ключ и возвращать логическое значение.','has has the membership-test type ℕ → Bool.','У has тип проверки принадлежности ℕ → Bool.')
    F('project-search','In Rattle’s generated prelude, fill the constructor wrapping a returned index i.','В порождённой прелюдии Rattle впишите конструктор, упаковывающий возвращённый индекс i.','result ≡ ___ i → get_elem? xs i ≡ Some key','Some','The Rattle constructor begins with a capital letter.','Конструктор Rattle начинается с заглавной буквы.','Some i is the successful optional result in this prelude.','Some i — успешный необязательный результат в этой прелюдии.')
    F('project-search-miss','A failed search rules out a key hit at every position. Fill the inequality symbol.','Неуспешный поиск исключает нахождение ключа в каждой позиции. Впишите знак неравенства.','result ≡ None → (i : ℕ) → get_elem? xs i ___ Some key','≢','A key hit must be ruled out, not asserted.','Нахождение ключа нужно исключить, а не утверждать.','≢ excludes equality with Some key.','≢ исключает равенство Some key.',('≢','≡','→'))
