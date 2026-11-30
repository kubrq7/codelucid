# -*- coding: utf-8 -*-
"""
CodeLucid - Soru Laboratuvarı (Quiz Lab) içerikleri, İngilizce + Türkçe.

Her alan şu iki biçimden biridir:
    ("English text", "Türkçe metin")   -> iki dilde farklı metin
    "text"                              -> iki dilde aynı metin (kod, çıktı, anahtar kelime vb.)

"answer" doğru seçeneğin 0'dan başlayan sırasıdır (dilden bağımsız).
Metinler basit HTML içerebilir (<code>, <br>, &lt; &gt;). Kod örnekleri çevrilmez.

Şablon tarafı: app/templates/quizzes/_engine.html  |  Yardımcı: get_quiz(quiz_id, lang)
"""

QUIZ_CONTENT = {'basic_info': {'unit': ('01. Python Indentation Rules & Variables',
                         '01. Python Girintileme Kuralları ve Değişkenler'),
                'code_style': 'inline',
                'questions': [{'title': ('01. Syntax Rules', '01. Söz Dizimi Kuralları'),
                               'statement': ('What happens if Python detects inconsistent indentation within '
                                             'the same block?',
                                             'Python aynı blok içinde tutarsız girintileme algılarsa ne '
                                             'olur?'),
                               'options': [('Python automatically fixes the indentation.',
                                            'Python girintilemeyi otomatik olarak düzeltir.'),
                                           ('Python raises an IndentationError.',
                                            'Python bir IndentationError hatası verir.'),
                                           ('Python ignores the indentation.',
                                            'Python girintilemeyi yok sayar.'),
                                           ('Python converts tabs into spaces.',
                                            'Python sekmeleri (tab) boşluğa dönüştürür.')],
                               'answer': 1,
                               'reason': ('Python uses indentation to define code blocks. If the indentation '
                                          'level is inconsistent, the interpreter stops execution and raises '
                                          'an IndentationError (or sometimes a related syntax error).',
                                          'Python kod bloklarını girintileme ile belirler. Girintileme '
                                          'düzeyi tutarsızsa yorumlayıcı çalışmayı durdurur ve '
                                          'IndentationError (bazen de ilgili bir söz dizimi hatası) verir.')},
                              {'title': ('02. Variable Creation', '02. Değişken Oluşturma'),
                               'statement': ('Which statement correctly creates a variable in Python?',
                                             "Python'da hangi deyim bir değişkeni doğru şekilde oluşturur?"),
                               'options': ['int x = 5', 'x := 5', 'x = 5', 'create x = 5'],
                               'answer': 2,
                               'reason': ('Variables are created automatically when you assign a value using '
                                          'the assignment operator (=). Python does not require explicit '
                                          'type declarations.',
                                          'Değişkenler, atama operatörü (=) ile bir değer atadığınızda '
                                          'otomatik olarak oluşur. Python açık bir tür bildirimi '
                                          'gerektirmez.')},
                              {'title': ('03. Advanced Outputs', '03. Gelişmiş Çıktılar'),
                               'statement': ('What is the output of the following code?\n'
                                             '\n'
                                             '<code>print("Hello", end=" ")</code>\n'
                                             '<code>print("World!")</code>',
                                             'Aşağıdaki kodun çıktısı nedir?\n'
                                             '\n'
                                             '<code>print("Hello", end=" ")</code>\n'
                                             '<code>print("World!")</code>'),
                               'options': ['Hello<br>World!', 'HelloWorld!', 'Hello World!', 'World! Hello'],
                               'answer': 2,
                               'reason': ('The end parameter replaces the default newline with a space, so '
                                          'the second print() continues on the same line.',
                                          'end parametresi varsayılan satır sonunu bir boşlukla değiştirir; '
                                          'bu yüzden ikinci print() aynı satırdan devam eder.')},
                              {'title': ('04. Mathematical Operations', '04. Matematiksel İşlemler'),
                               'statement': ('Which statement prints the result of a mathematical operation?',
                                             'Hangi deyim bir matematiksel işlemin sonucunu yazdırır?'),
                               'options': ['print("5 * 2")',
                                           'print(5 * 2)',
                                           'print("10")',
                                           'print("5", "*", "2")'],
                               'answer': 1,
                               'reason': ('Numbers written without quotation marks are treated as numeric '
                                          'values. Python evaluates the expression first and then prints the '
                                          'result.',
                                          'Tırnak işareti olmadan yazılan sayılar sayısal değer olarak ele '
                                          'alınır. Python önce ifadeyi hesaplar, sonra sonucu yazdırır.')},
                              {'title': ('05. Data Types Consolidation',
                                         '05. Veri Tiplerinin Pekiştirilmesi'),
                               'statement': ('Which statement correctly combines text and a number?',
                                             'Hangi deyim metin ile sayıyı doğru şekilde birleştirir?'),
                               'options': ['print("I am" + 20 + "years old")',
                                           'print("I am", 20, "years old")',
                                           'print("I am" 20 "years old")',
                                           'print(20 "years old")'],
                               'answer': 1,
                               'reason': ('Using commas allows print() to display different data types '
                                          'together. Python automatically inserts spaces between the values.',
                                          'Virgül kullanmak print() fonksiyonunun farklı veri tiplerini '
                                          'birlikte göstermesini sağlar. Python değerlerin arasına otomatik '
                                          'olarak boşluk koyar.')},
                              {'title': ('06. Semicolon Function', '06. Noktalı Virgül İşlevi'),
                               'statement': ('What is the purpose of the semicolon (;) in Python?',
                                             "Python'da noktalı virgülün (;) amacı nedir?"),
                               'options': [('It starts a comment.', 'Yorum satırı başlatır.'),
                                           ('It separates multiple statements on the same line.',
                                            'Aynı satırdaki birden fazla deyimi birbirinden ayırır.'),
                                           ('It ends every Python statement.',
                                            'Her Python deyimini sonlandırır.'),
                                           ('It defines a new block.', 'Yeni bir blok tanımlar.')],
                               'answer': 1,
                               'reason': ('Although Python code is usually written one statement per line, '
                                          'semicolons allow multiple statements to be written on a single '
                                          'line.',
                                          'Python kodu genellikle her satıra tek deyim yazılarak yazılsa da '
                                          'noktalı virgül, birden fazla deyimin tek satırda yazılmasına izin '
                                          'verir.')},
                              {'title': ('07. Code Comments', '07. Kod Yorumları'),
                               'statement': ('Which symbol is used to create a single-line comment in '
                                             'Python?',
                                             "Python'da tek satırlık yorum oluşturmak için hangi sembol "
                                             'kullanılır?'),
                               'options': ['//', '/* */', '#', '&lt;!-- --&gt;'],
                               'answer': 2,
                               'reason': ('Python uses the hash symbol (#) for single-line comments. '
                                          'Everything after # on that line is ignored by the interpreter.',
                                          'Python tek satırlık yorumlar için diyez (#) sembolünü kullanır. O '
                                          'satırda # işaretinden sonraki her şey yorumlayıcı tarafından yok '
                                          'sayılır.')},
                              {'title': ('08. Comment Purposes', '08. Yorumların Amacı'),
                               'statement': ('What is the primary purpose of comments in Python code?',
                                             'Python kodundaki yorumların temel amacı nedir?'),
                               'options': [('To make the program run faster.',
                                            'Programı daha hızlı çalıştırmak.'),
                                           ('To create variables automatically.',
                                            'Değişkenleri otomatik olarak oluşturmak.'),
                                           ('To explain the code for humans without affecting execution.',
                                            'Kodu, çalışmayı etkilemeden insanlar için açıklamak.'),
                                           ('To print hidden messages.', 'Gizli mesajlar yazdırmak.')],
                               'answer': 2,
                               'reason': ('Comments improve readability and maintainability. They are '
                                          'ignored by Python during execution and do not change the '
                                          "program's behavior.",
                                          'Yorumlar okunabilirliği ve sürdürülebilirliği artırır. Python '
                                          'çalışma sırasında onları yok sayar ve programın davranışını '
                                          'değiştirmezler.')}]},
 'variables': {'unit': ('02. Variables Quiz', '02. Değişkenler Sınavı'),
               'code_style': 'block',
               'questions': [{'title': ('01. Code Execution Flow', '01. Kodun Çalışma Akışı'),
                              'statement': ('In what order does Python execute statements in a program?',
                                            'Python bir programdaki deyimleri hangi sırayla çalıştırır?'),
                              'options': [('From bottom to top', 'Aşağıdan yukarıya'),
                                          ('Randomly', 'Rastgele'),
                                          ('From top to bottom', 'Yukarıdan aşağıya'),
                                          ('Alphabetically', 'Alfabetik sırayla')],
                              'answer': 2,
                              'reason': ('Python executes statements sequentially from the first line to the '
                                         'last unless control structures (such as loops or conditions) '
                                         'change the flow.',
                                         'Döngüler veya koşullar gibi kontrol yapıları akışı değiştirmediği '
                                         'sürece Python deyimleri ilk satırdan son satıra kadar sırayla '
                                         'çalıştırır.')},
                             {'title': ('02. Statement Outputs', '02. Deyim Çıktıları'),
                              'statement': ('What is the output of the following code?\n'
                                            '<code>print("First")\n'
                                            'print("Second")\n'
                                            'print("Third")</code>',
                                            'Aşağıdaki kodun çıktısı nedir?\n'
                                            '<code>print("First")\n'
                                            'print("Second")\n'
                                            'print("Third")</code>'),
                              'options': ['Third<br>Second<br>First',
                                          'First<br>Second<br>Third',
                                          'First Third Second',
                                          ('Python raises an error.', 'Python hata verir.')],
                              'answer': 1,
                              'reason': ('Python executes each statement in the exact order it appears.',
                                         'Python her deyimi göründüğü sırayla çalıştırır.')},
                             {'title': ('03. Dynamic Typing', '03. Dinamik Tipleme'),
                              'statement': ('What is dynamic typing in Python?',
                                            "Python'da dinamik tipleme nedir?"),
                              'options': [('Variables cannot change their data type.',
                                           'Değişkenler veri tiplerini değiştiremez.'),
                                          ('Variables must be declared before use.',
                                           'Değişkenler kullanılmadan önce bildirilmelidir.'),
                                          ('A variable can hold different data types during execution.',
                                           'Bir değişken çalışma sırasında farklı veri tiplerini tutabilir.'),
                                          ('Python automatically converts every value into a string.',
                                           'Python her değeri otomatik olarak metne (string) çevirir.')],
                              'answer': 2,
                              'reason': ('Python variables are dynamically typed, meaning the same variable '
                                         'can store different types of values at different times.',
                                         'Python değişkenleri dinamik tiplidir; yani aynı değişken farklı '
                                         'zamanlarda farklı türde değerler saklayabilir.')},
                             {'title': ('04. Variable Reassignment', '04. Değişkeni Yeniden Atama'),
                              'statement': ('What is the final data type of x?\n'
                                            '<code>x = 4\n'
                                            'x = "Sally"</code>',
                                            'x değişkeninin son veri tipi nedir?\n'
                                            '<code>x = 4\n'
                                            'x = "Sally"</code>'),
                              'options': ['int', 'float', 'str', 'bool'],
                              'answer': 2,
                              'reason': ('The second assignment replaces the previous value. The latest '
                                         "assignment determines the variable's current type.",
                                         'İkinci atama önceki değerin yerini alır. En son atama, değişkenin '
                                         'o anki tipini belirler.')},
                             {'title': ('05. Data Casting', '05. Veri Tipi Dönüşümü'),
                              'statement': ('Which function converts a value into a floating-point number?',
                                            'Hangi fonksiyon bir değeri ondalıklı (kayan noktalı) sayıya '
                                            'dönüştürür?'),
                              'options': ['str()', 'int()', 'float()', 'type()'],
                              'answer': 2,
                              'reason': ('The float() function converts compatible values into '
                                         'floating-point numbers.',
                                         'float() fonksiyonu uygun değerleri ondalıklı sayıya dönüştürür.')},
                             {'title': ('06. The Type Function', '06. type Fonksiyonu'),
                              'statement': ('What is the output of the following statement?\n'
                                            '<code>print(type(5))</code>',
                                            'Aşağıdaki deyimin çıktısı nedir?\n<code>print(type(5))</code>'),
                              'options': ["&lt;class 'str'&gt;",
                                          "&lt;class 'float'&gt;",
                                          "&lt;class 'int'&gt;",
                                          'int'],
                              'answer': 2,
                              'reason': ('The type() function returns the exact data type of the object.',
                                         'type() fonksiyonu nesnenin tam veri tipini döndürür.')},
                             {'title': ('07. Naming Conventions', '07. İsimlendirme Kuralları'),
                              'statement': ('Which statement about variable names is correct?',
                                            'Değişken isimleriyle ilgili hangi ifade doğrudur?'),
                              'options': [('age and Age are the same variable.',
                                           'age ve Age aynı değişkendir.'),
                                          ('Python ignores uppercase and lowercase letters.',
                                           'Python büyük ve küçük harf farkını yok sayar.'),
                                          ('age and Age are different variables.',
                                           'age ve Age farklı değişkenlerdir.'),
                                          ('Variable names cannot contain uppercase letters.',
                                           'Değişken isimleri büyük harf içeremez.')],
                              'answer': 2,
                              'reason': ('Python is case-sensitive. Changing the capitalization creates a '
                                         'completely different variable.',
                                         'Python büyük/küçük harfe duyarlıdır. Büyük-küçük harf kullanımını '
                                         'değiştirmek tamamen farklı bir değişken oluşturur.')},
                             {'title': ('08. Multiple Assignments', '08. Çoklu Atama'),
                              'statement': ('Which statement correctly assigns one value to three variables?',
                                            'Hangi deyim üç değişkene aynı değeri doğru şekilde atar?'),
                              'options': ['x, y, z = "apple"',
                                          'x = y = z = "apple"',
                                          'x = ("apple", "apple", "apple")',
                                          'x := y := z = "apple"'],
                              'answer': 1,
                              'reason': ('Using chained assignment stores the same value in multiple '
                                         'variables.',
                                         'Zincirleme atama kullanmak aynı değeri birden fazla değişkende '
                                         'saklar.')},
                             {'title': ('09. Variable Scope', '09. Değişken Kapsamı'),
                              'statement': ('Where is a local variable accessible?',
                                            'Yerel (local) bir değişkene nerede erişilebilir?'),
                              'options': [('Anywhere in the program.', 'Programın her yerinde.'),
                                          ('Only inside the function where it was created.',
                                           'Yalnızca oluşturulduğu fonksiyonun içinde.'),
                                          ('Only outside the function.', 'Yalnızca fonksiyonun dışında.'),
                                          ('In every imported module.', 'İçe aktarılan her modülde.')],
                              'answer': 1,
                              'reason': ('A local variable exists only within the function where it is '
                                         'defined.',
                                         'Yerel bir değişken yalnızca tanımlandığı fonksiyonun içinde var '
                                         'olur.')},
                             {'title': ('10. Operations & Errors', '10. İşlemler ve Hatalar'),
                              'statement': ('Which statement causes a TypeError?',
                                            'Hangi deyim TypeError hatasına neden olur?'),
                              'options': ['print("Age:", 20)',
                                          'print("Age " + str(20))',
                                          'print("Age " + 20)',
                                          'print(20)'],
                              'answer': 2,
                              'reason': ('The + operator cannot concatenate a string and an integer '
                                         'directly. Convert the integer to a string first or use commas in '
                                         'print().',
                                         '+ operatörü bir metni (string) ve bir tam sayıyı doğrudan '
                                         'birleştiremez. Önce tam sayıyı metne çevirin ya da print() içinde '
                                         'virgül kullanın.')}]},
 'types_numbers': {'unit': ('03. Data Types Overview', '03. Veri Tiplerine Genel Bakış'),
                   'code_style': 'block',
                   'questions': [{'title': ('01. Built-in Numeric Types', '01. Yerleşik Sayısal Tipler'),
                                  'statement': ('Which of the following correctly lists all built-in numeric '
                                                'data types in Python?',
                                                "Aşağıdakilerden hangisi Python'daki tüm yerleşik sayısal "
                                                'veri tiplerini doğru şekilde listeler?'),
                                  'options': ['int, float, decimal',
                                              'int, float, complex',
                                              'int, double, float',
                                              'integer, float, complex'],
                                  'answer': 1,
                                  'reason': ('Python has three built-in numeric types: int (whole), float '
                                             "(decimal), and complex (with j). 'double' does not exist in "
                                             'Python.',
                                             "Python'da üç yerleşik sayısal tip vardır: int (tam sayı), "
                                             'float (ondalıklı sayı) ve complex (j ile yazılan karmaşık '
                                             "sayı). Python'da 'double' diye bir tip yoktur.")},
                                 {'title': ('02. Range Type', '02. Range Tipi'),
                                  'statement': ('What will be printed?\n'
                                                '<code>x = range(5)\n'
                                                'print(type(x))</code>',
                                                'Ne yazdırılır?\n<code>x = range(5)\nprint(type(x))</code>'),
                                  'options': ["&lt;class 'list'&gt;",
                                              "&lt;class 'tuple'&gt;",
                                              "&lt;class 'range'&gt;",
                                              "&lt;class 'sequence'&gt;"],
                                  'answer': 2,
                                  'reason': ('range() returns a specific range object. It is not a list by '
                                             'default; to get a list, you must cast it using list(range(5)).',
                                             'range() belirli bir range nesnesi döndürür. Varsayılan olarak '
                                             'bir liste değildir; liste elde etmek için list(range(5)) ile '
                                             'dönüştürmeniz gerekir.')},
                                 {'title': ('03. Immutability', '03. Değiştirilemezlik (Immutability)'),
                                  'statement': ('Which data type is immutable?',
                                                'Hangi veri tipi değiştirilemezdir (immutable)?'),
                                  'options': ['list', 'dict', 'tuple', 'bytearray'],
                                  'answer': 2,
                                  'reason': ('Tuples cannot be modified after creation. Lists, dictionaries, '
                                             'and bytearrays are mutable.',
                                             'Demetler (tuple) oluşturulduktan sonra değiştirilemez. '
                                             'Listeler, sözlükler ve bytearray nesneleri ise '
                                             'değiştirilebilirdir (mutable).')},
                                 {'title': ('04. Set Properties', '04. Küme Özellikleri'),
                                  'statement': ('Which statement about a set is TRUE?',
                                                'Bir küme (set) ile ilgili hangi ifade DOĞRUDUR?'),
                                  'options': [('It preserves duplicate values.',
                                               'Yinelenen değerleri korur.'),
                                              ('It stores key-value pairs.',
                                               'Anahtar-değer çiftlerini saklar.'),
                                              ('It only stores unique values.',
                                               'Yalnızca benzersiz değerleri saklar.'),
                                              ('It is always ordered.', 'Her zaman sıralıdır.')],
                                  'answer': 2,
                                  'reason': ('Sets are collections of unique elements and are inherently '
                                             'unordered.',
                                             'Kümeler benzersiz öğelerden oluşan koleksiyonlardır ve doğası '
                                             'gereği sırasızdır.')},
                                 {'title': ('05. Key-Value Pairs', '05. Anahtar-Değer Çiftleri'),
                                  'statement': ('Which object stores data using key-value pairs?',
                                                'Hangi nesne veriyi anahtar-değer çiftleriyle saklar?'),
                                  'options': ['tuple', 'dict', 'list', 'set'],
                                  'answer': 1,
                                  'reason': ('A dictionary (dict) maps unique keys to values.',
                                             'Sözlük (dict), benzersiz anahtarları değerlerle eşleştirir.')},
                                 {'title': ('06. The None Type', '06. None Tipi'),
                                  'statement': ('What will be printed?\n'
                                                '<code>x = None\n'
                                                'print(type(x))</code>',
                                                'Ne yazdırılır?\n<code>x = None\nprint(type(x))</code>'),
                                  'options': ["&lt;class 'None'&gt;",
                                              "&lt;class 'null'&gt;",
                                              "&lt;class 'NoneType'&gt;",
                                              "&lt;class 'empty'&gt;"],
                                  'answer': 2,
                                  'reason': ("In Python, the type of the 'None' object is 'NoneType'.",
                                             "Python'da 'None' nesnesinin tipi 'NoneType'tır.")},
                                 {'title': ('07. Binary Mutable Type',
                                            '07. Değiştirilebilir İkili (Binary) Tip'),
                                  'statement': ('Which binary type is mutable?',
                                                'Hangi ikili (binary) tip değiştirilebilirdir (mutable)?'),
                                  'options': ['bytes', 'memoryview', 'bytearray', 'frozenset'],
                                  'answer': 2,
                                  'reason': ('bytearray is the mutable version of binary data, whereas bytes '
                                             'is immutable.',
                                             'bytearray ikili verinin değiştirilebilir sürümüdür; bytes ise '
                                             'değiştirilemezdir.')},
                                 {'title': ('08. Boolean Type', '08. Boolean Tipi'),
                                  'statement': ('Which data type is specifically designed to represent True '
                                                'or False?',
                                                'Hangi veri tipi özellikle True veya False değerlerini '
                                                'temsil etmek için tasarlanmıştır?'),
                                  'options': ['int', 'bool', 'binary', 'logical'],
                                  'answer': 1,
                                  'reason': ('The bool type is used for Boolean values, though they behave '
                                             'as 1 and 0 in numeric contexts.',
                                             'bool tipi mantıksal (Boolean) değerler için kullanılır; ancak '
                                             'sayısal bağlamlarda 1 ve 0 gibi davranır.')},
                                 {'title': '09. Frozenset',
                                  'statement': ('Which statement correctly describes a frozenset?',
                                                "Hangi ifade frozenset'i doğru şekilde tanımlar?"),
                                  'options': [('It stores duplicate elements.', 'Yinelenen öğeleri saklar.'),
                                              ('It is an immutable version of a set.',
                                               'Bir kümenin (set) değiştirilemez sürümüdür.'),
                                              ('It stores elements in insertion order.',
                                               'Öğeleri ekleme sırasına göre saklar.'),
                                              ('It behaves exactly like a list.',
                                               'Tamamen bir liste gibi davranır.')],
                                  'answer': 1,
                                  'reason': ('A frozenset is just a set that cannot be changed after '
                                             'creation.',
                                             'Frozenset, oluşturulduktan sonra değiştirilemeyen bir '
                                             'kümedir.')},
                                 {'title': ('10. Sequence Types', '10. Dizi (Sequence) Tipleri'),
                                  'statement': ('Which of the following belongs to the Sequence Types '
                                                'category?',
                                                'Aşağıdakilerden hangisi dizi (Sequence) tipleri '
                                                'kategorisine aittir?'),
                                  'options': ['dict', 'list', 'set', 'bool'],
                                  'answer': 1,
                                  'reason': ('Lists, tuples, and ranges are built-in sequence types.',
                                             'Listeler, demetler ve range nesneleri yerleşik dizi '
                                             'tipleridir.')},
                                 {'title': ('11. Byte Type', '11. Byte Tipi'),
                                  'statement': ('What will be printed?\n'
                                                '<code>x = b"Python"\n'
                                                'print(type(x))</code>',
                                                'Ne yazdırılır?\n<code>x = b"Python"\nprint(type(x))</code>'),
                                  'options': ["&lt;class 'str'&gt;",
                                              "&lt;class 'bytearray'&gt;",
                                              "&lt;class 'bytes'&gt;",
                                              "&lt;class 'binary'&gt;"],
                                  'answer': 2,
                                  'reason': ("Prefixing a string with 'b' creates an immutable bytes object.",
                                             "Bir metnin başına 'b' koymak değiştirilemez bir bytes nesnesi "
                                             'oluşturur.')},
                                 {'title': '12. Memoryview',
                                  'statement': ('Which statement about memoryview is correct?',
                                                'memoryview ile ilgili hangi ifade doğrudur?'),
                                  'options': [('It creates a new copy of binary data.',
                                               'İkili verinin yeni bir kopyasını oluşturur.'),
                                              ('It directly accesses the memory buffer of another object.',
                                               'Başka bir nesnenin bellek tamponuna doğrudan erişir.'),
                                              ('It converts bytes into strings.',
                                               'Bytes değerlerini metne çevirir.'),
                                              ('It is identical to bytearray.', 'bytearray ile aynıdır.')],
                                  'answer': 1,
                                  'reason': ('memoryview allows access to binary object buffers without '
                                             'creating a new copy, making it highly memory-efficient.',
                                             'memoryview, yeni bir kopya oluşturmadan ikili nesnelerin '
                                             'tamponlarına erişmeyi sağlar; bu da onu bellek açısından çok '
                                             'verimli yapar.')}]},
 'numbers_random': {'unit': ('04. Numbers and Random Quiz', '04. Sayılar ve Rastgelelik Sınavı'),
                    'code_style': 'block',
                    'questions': [{'title': ('01. Float Recognition', '01. Float Tanıma'),
                                   'statement': ('Which of the following values is automatically recognized '
                                                 'as a float in Python?',
                                                 "Aşağıdaki değerlerden hangisi Python'da otomatik olarak "
                                                 'float olarak tanınır?'),
                                   'options': ['25', '25.0', '25j', '"25.0"'],
                                   'answer': 1,
                                   'reason': ('25.0 contains a decimal point, so Python automatically treats '
                                              'it as a float.',
                                              '25.0 ondalık nokta içerdiği için Python onu otomatik olarak '
                                              'float kabul eder.')},
                                  {'title': ('02. Integers', '02. Tam Sayılar'),
                                   'statement': ('Which statement about Python integers (int) is correct?',
                                                 'Python tam sayıları (int) ile ilgili hangi ifade '
                                                 'doğrudur?'),
                                   'options': [('Integers always contain a decimal point.',
                                                'Tam sayılar her zaman ondalık nokta içerir.'),
                                               ('Integers can only store positive values.',
                                                'Tam sayılar yalnızca pozitif değerleri saklayabilir.'),
                                               ('Integers represent whole numbers without decimal places.',
                                                'Tam sayılar ondalık basamağı olmayan bütün sayıları temsil '
                                                'eder.'),
                                               ('Integers have a fixed maximum length.',
                                                'Tam sayıların sabit bir en büyük uzunluğu vardır.')],
                                   'answer': 2,
                                   'reason': ('An int stores whole numbers (positive, negative, or zero) '
                                              'with arbitrary precision.',
                                              'int, bütün sayıları (pozitif, negatif veya sıfır) keyfi '
                                              'hassasiyetle saklar.')},
                                  {'title': ('03. Scientific Notation', '03. Bilimsel Gösterim'),
                                   'statement': ('What is the value of the following expression?\n'
                                                 '<code>35e3</code>',
                                                 'Aşağıdaki ifadenin değeri nedir?\n<code>35e3</code>'),
                                   'options': ['35', '350', '3500', '35000.0'],
                                   'answer': 3,
                                   'reason': ('35e3 means 35 × 10³, which equals 35000.0. Scientific '
                                              'notation always produces a float.',
                                              '35e3, 35 × 10³ anlamına gelir ve 35000.0 değerine eşittir. '
                                              'Bilimsel gösterim her zaman float üretir.')},
                                  {'title': ('04. Type Output', '04. Tip Çıktısı'),
                                   'statement': ('What will be printed?\n<code>print(type(12E4))</code>',
                                                 'Ne yazdırılır?\n<code>print(type(12E4))</code>'),
                                   'options': ["&lt;class 'int'&gt;",
                                               "&lt;class 'float'&gt;",
                                               "&lt;class 'complex'&gt;",
                                               "&lt;class 'str'&gt;"],
                                   'answer': 1,
                                   'reason': ('Numbers written using scientific notation (e or E) are always '
                                              'stored as float values.',
                                              'Bilimsel gösterimle (e veya E) yazılan sayılar her zaman '
                                              'float değeri olarak saklanır.')},
                                  {'title': ('05. Conversion', '05. Dönüşüm'),
                                   'statement': ('What will be the value of x?\n<code>x = int(8.9)</code>',
                                                 'x değişkeninin değeri ne olur?\n<code>x = int(8.9)</code>'),
                                   'options': ['9', '8', '8.9', ('Error', 'Hata')],
                                   'answer': 1,
                                   'reason': ('int() removes the decimal part instead of rounding.',
                                              'int() ondalık kısmı yuvarlamak yerine atar.')},
                                  {'title': '06. TypeError',
                                   'statement': ('Which conversion will raise an error?',
                                                 'Hangi dönüşüm hata verir?'),
                                   'options': ['float(10)', 'complex(7)', 'int(5.6)', 'int(3j)'],
                                   'answer': 3,
                                   'reason': ('Python cannot convert a complex number directly to int or '
                                              'float.',
                                              'Python, karmaşık (complex) bir sayıyı doğrudan int veya '
                                              "float'a dönüştüremez.")},
                                  {'title': ('07. Random Ranges', '07. Rastgele Aralıklar'),
                                   'statement': ('Which statement about random.randrange(1, 10) is correct?',
                                                 'random.randrange(1, 10) ile ilgili hangi ifade doğrudur?'),
                                   'options': [('It generates numbers from 1 to 10, including both.',
                                                "1'den 10'a kadar, ikisi de dâhil sayılar üretir."),
                                               ('It generates numbers from 1 to 9.',
                                                "1'den 9'a kadar sayılar üretir."),
                                               ('It generates numbers from 0 to 9.',
                                                "0'dan 9'a kadar sayılar üretir."),
                                               ('It always returns the same number.',
                                                'Her zaman aynı sayıyı döndürür.')],
                                   'answer': 1,
                                   'reason': ('random.randrange(start, stop) includes the start value but '
                                              'excludes the stop value.',
                                              'random.randrange(start, stop) başlangıç değerini içerir, '
                                              'bitiş değerini içermez.')}]},
 'strings': {'unit': ('05. Strings Quiz', '05. Metinler (String) Sınavı'),
             'code_style': 'block',
             'questions': [{'title': ('01. String Immutability', "01. String'lerin Değiştirilemezliği"),
                            'statement': ('Which statement about Python strings is TRUE?',
                                          "Python string'leri ile ilgili hangi ifade DOĞRUDUR?"),
                            'options': [('String methods permanently modify the original string.',
                                         "String metotları orijinal string'i kalıcı olarak değiştirir."),
                                        ('Strings are mutable objects.',
                                         "String'ler değiştirilebilir nesnelerdir."),
                                        ('Most string methods return a new string without changing the '
                                         'original one.',
                                         'Çoğu string metodu, orijinali değiştirmeden yeni bir string '
                                         'döndürür.'),
                                        ('Strings cannot be indexed.', "String'ler indekslenemez.")],
                            'answer': 2,
                            'reason': ('Strings are immutable. Methods like upper() return a new string; the '
                                       'original remains unchanged.',
                                       "String'ler değiştirilemezdir (immutable). upper() gibi metotlar yeni "
                                       'bir string döndürür; orijinal olduğu gibi kalır.')},
                           {'title': ('02. Indexing', '02. İndeksleme'),
                            'statement': ('What will be printed?\n'
                                          '<code>text = "Python"\n'
                                          'print(text[2])</code>',
                                          'Ne yazdırılır?\n<code>text = "Python"\nprint(text[2])</code>'),
                            'options': ['P', 't', 'h', 'y'],
                            'answer': 1,
                            'reason': ('Python uses zero-based indexing. Index 2 refers to the third '
                                       "character ('t').",
                                       'Python sıfırdan başlayan indeksleme kullanır. 2. indeks üçüncü '
                                       "karakteri ('t') gösterir.")},
                           {'title': ('03. Slicing', '03. Dilimleme (Slicing)'),
                            'statement': ('What will be printed?\n'
                                          '<code>text = "Programming"\n'
                                          'print(text[3:7])</code>',
                                          'Ne yazdırılır?\n'
                                          '<code>text = "Programming"\n'
                                          'print(text[3:7])</code>'),
                            'options': ['gram', 'gramm', 'ogra', 'ramm'],
                            'answer': 0,
                            'reason': ('Slicing [start:end] includes the start index but excludes the end '
                                       'index.',
                                       'Dilimleme [start:end], başlangıç indeksini içerir ancak bitiş '
                                       'indeksini içermez.')},
                           {'title': ('04. Partial Slicing', '04. Kısmi Dilimleme'),
                            'statement': ('What will be printed?\n'
                                          '<code>text = "Python"\n'
                                          'print(text[:4])</code>',
                                          'Ne yazdırılır?\n<code>text = "Python"\nprint(text[:4])</code>'),
                            'options': ['Pyth', 'Python', 'ytho', 'Pyt'],
                            'answer': 0,
                            'reason': ('If the start is omitted, it defaults to 0.',
                                       'Başlangıç belirtilmezse varsayılan olarak 0 alınır.')},
                           {'title': ('05. String Methods', '05. String Metotları'),
                            'statement': ('What will be printed?\n'
                                          '<code>text = "Python"\n'
                                          'text.upper()\n'
                                          'print(text)</code>',
                                          'Ne yazdırılır?\n'
                                          '<code>text = "Python"\n'
                                          'text.upper()\n'
                                          'print(text)</code>'),
                            'options': ['PYTHON', 'Python', 'python', ('Error', 'Hata')],
                            'answer': 1,
                            'reason': ('Because strings are immutable, upper() returns a new string. Since '
                                       "it wasn't assigned, 'text' remains as is.",
                                       "String'ler değiştirilemez olduğu için upper() yeni bir string "
                                       "döndürür. Sonuç bir değişkene atanmadığından 'text' olduğu gibi "
                                       'kalır.')},
                           {'title': ("06. The 'in' Operator", "06. 'in' Operatörü"),
                            'statement': ('Which expression returns True?\n'
                                          '<code>text = "Python Programming"</code>',
                                          'Hangi ifade True döndürür?\n'
                                          '<code>text = "Python Programming"</code>'),
                            'options': ['"python" in text',
                                        '"Programming" in text',
                                        '"coding" in text',
                                        '"Python" not in text'],
                            'answer': 1,
                            'reason': ("The 'in' operator is case-sensitive.",
                                       "'in' operatörü büyük/küçük harfe duyarlıdır.")},
                           {'title': ('07. Stripping Whitespace', '07. Boşlukları Temizleme'),
                            'statement': ('What will be printed?\n'
                                          '<code>text = "  Hello  "\n'
                                          'print(text.strip())</code>',
                                          'Ne yazdırılır?\n'
                                          '<code>text = "  Hello  "\n'
                                          'print(text.strip())</code>'),
                            'options': ['"Hello"', '"  Hello  "', '"Hello  "', '"  Hello"'],
                            'answer': 0,
                            'reason': ('strip() removes leading and trailing whitespace.',
                                       'strip(), baştaki ve sondaki boşlukları kaldırır.')},
                           {'title': ('08. Splitting Strings', "08. String'leri Bölme"),
                            'statement': ('What is the output?\n'
                                          '<code>text = "apple,banana,cherry"\n'
                                          'print(text.split(","))</code>',
                                          'Çıktı nedir?\n'
                                          '<code>text = "apple,banana,cherry"\n'
                                          'print(text.split(","))</code>'),
                            'options': ['"apple" "banana" "cherry"',
                                        "('apple', 'banana', 'cherry')",
                                        "['apple', 'banana', 'cherry']",
                                        "{'apple', 'banana', 'cherry'}"],
                            'answer': 2,
                            'reason': ('split() turns a string into a list.',
                                       "split() bir string'i listeye dönüştürür.")},
                           {'title': ('09. F-strings', "09. F-string'ler"),
                            'statement': ('What will be printed?\n'
                                          '<code>name = "Kubra"\n'
                                          'age = 19\n'
                                          'print(f"{name} is {age} years old.")</code>',
                                          'Ne yazdırılır?\n'
                                          '<code>name = "Kubra"\n'
                                          'age = 19\n'
                                          'print(f"{name} is {age} years old.")</code>'),
                            'options': ['{name} is {age} years old.',
                                        'Kubra is 19 years old.',
                                        'Kubra age 19',
                                        ('Error', 'Hata')],
                            'answer': 1,
                            'reason': ('f-strings allow direct variable insertion using curly braces.',
                                       "f-string'ler süslü parantezler kullanarak değişkenlerin doğrudan "
                                       'metne eklenmesini sağlar.')},
                           {'title': ('10. Escape Sequences', '10. Kaçış Dizileri (Escape Sequences)'),
                            'statement': ('Which escape sequence inserts a new line into a string?',
                                          "Hangi kaçış dizisi string'e yeni bir satır ekler?"),
                            'options': ['\\t', '\\\\', '\\"', '\\n'],
                            'answer': 3,
                            'reason': ('\\n is the newline character.', '\\n yeni satır karakteridir.')}]},
 'booleans': {'unit': ('06. Booleans Quiz', '06. Mantıksal Değerler (Boolean) Sınavı'),
              'code_style': 'block',
              'questions': [{'title': ('01. Comparison Result', '01. Karşılaştırma Sonucu'),
                             'statement': ('What will be printed?\n<code>print(15 > 8)</code>',
                                           'Ne yazdırılır?\n<code>print(15 > 8)</code>'),
                             'options': ['15', '8', 'True', 'False'],
                             'answer': 2,
                             'reason': ('Comparison operators return a Boolean value. 15 > 8 is True.',
                                        'Karşılaştırma operatörleri bir Boolean değeri döndürür. 15 > 8 '
                                        "ifadesi True'dur.")},
                            {'title': ('02. Falsy Values', '02. Falsy Değerler'),
                             'statement': ('Which of the following expressions evaluates to False?',
                                           'Aşağıdaki ifadelerden hangisi False olarak değerlendirilir?'),
                             'options': ['bool("Python")', 'bool(1)', 'bool([])', 'bool(-5)'],
                             'answer': 2,
                             'reason': ('An empty list ([]) is a falsy value. Non-empty objects evaluate to '
                                        'True.',
                                        'Boş bir liste ([]) falsy bir değerdir. Boş olmayan nesneler True '
                                        'olarak değerlendirilir.')},
                            {'title': ('03. Truthy Check', '03. Truthy Kontrolü'),
                             'statement': ('Which value is considered truthy in Python?',
                                           "Python'da hangi değer truthy (doğru gibi davranan) kabul "
                                           'edilir?'),
                             'options': ['""', '0', 'None', '"0"'],
                             'answer': 3,
                             'reason': ('A non-empty string is always truthy, even if it contains "0".',
                                        'Boş olmayan bir string, "0" içerse bile her zaman truthy\'dir.')},
                            {'title': ('04. Empty Structures', '04. Boş Yapılar'),
                             'statement': ('What will be printed?\n<code>print(bool({}))</code>',
                                           'Ne yazdırılır?\n<code>print(bool({}))</code>'),
                             'options': ['True', 'False', '{}', ('Error', 'Hata')],
                             'answer': 1,
                             'reason': ('An empty dictionary ({}) evaluates to False because it contains no '
                                        'elements.',
                                        'Boş bir sözlük ({}) hiç öğe içermediği için False olarak '
                                        'değerlendirilir.')},
                            {'title': ('05. Functions & Booleans', '05. Fonksiyonlar ve Boolean Değerler'),
                             'statement': ('What will be printed?\n'
                                           '<code>def check():\n'
                                           '    return True\n'
                                           'print(check())</code>',
                                           'Ne yazdırılır?\n'
                                           '<code>def check():\n'
                                           '    return True\n'
                                           'print(check())</code>'),
                             'options': [('YES!', 'EVET!'), 'check', 'True', ('Error', 'Hata')],
                             'answer': 2,
                             'reason': ('The function returns the Boolean value True, and print() displays '
                                        'it.',
                                        'Fonksiyon True Boolean değerini döndürür ve print() onu ekrana '
                                        'yazdırır.')},
                            {'title': ('06. Type Checking', '06. Tip Kontrolü'),
                             'statement': ('What will be the output?\n'
                                           '<code>x = 200\n'
                                           'print(isinstance(x, int))</code>',
                                           'Çıktı ne olur?\n<code>x = 200\nprint(isinstance(x, int))</code>'),
                             'options': ['200', 'int', 'True', 'False'],
                             'answer': 2,
                             'reason': ('isinstance() returns True if the object is an instance of the '
                                        'class.',
                                        'isinstance(), nesne ilgili sınıfın bir örneğiyse True döndürür.')},
                            {'title': ('07. Boolean Conversion', '07. Boolean Dönüşümü'),
                             'statement': ('Which statement about bool() is correct?',
                                           'bool() ile ilgili hangi ifade doğrudur?'),
                             'options': [('bool() only works with numbers.',
                                          'bool() yalnızca sayılarla çalışır.'),
                                         ('bool() converts any value to either True or False.',
                                          'bool() her değeri True ya da False değerine dönüştürür.'),
                                         ('bool() always returns True.', 'bool() her zaman True döndürür.'),
                                         ('bool() only accepts Boolean values.',
                                          'bool() yalnızca Boolean değerleri kabul eder.')],
                             'answer': 1,
                             'reason': ('bool() evaluates truthiness and maps values to True/False.',
                                        'bool(), değerin truthy olup olmadığını değerlendirir ve değerleri '
                                        "True/False'a eşler.")},
                            {'title': ('08. Bonus: Truthy Trap', '08. Bonus: Truthy Tuzağı'),
                             'statement': ('Which of the following values evaluates to True when passed to '
                                           'bool()?',
                                           "Aşağıdaki değerlerden hangisi bool()'a verildiğinde True olarak "
                                           'değerlendirilir?'),
                             'options': ['[]', '{}', '""', '[0]'],
                             'answer': 3,
                             'reason': ('An empty list is falsy, but a non-empty list (even containing 0) is '
                                        'truthy.',
                                        "Boş bir liste falsy'dir; ancak boş olmayan bir liste (0 içerse "
                                        "bile) truthy'dir.")}]},
 'operators': {'unit': ('07. Operators Quiz', '07. Operatörler Sınavı'),
               'code_style': 'block',
               'questions': [{'title': ('01. Division Operator', '01. Bölme Operatörü'),
                              'statement': ('What will be printed?\n<code>print(10 / 4)</code>',
                                            'Ne yazdırılır?\n<code>print(10 / 4)</code>'),
                              'options': ['2', '2.0', '2.5', '3'],
                              'answer': 2,
                              'reason': ('The / operator performs standard division and always returns a '
                                         'float.',
                                         '/ operatörü normal bölme yapar ve her zaman float döndürür.')},
                             {'title': ('02. Floor Division', '02. Tam Bölme (Floor Division)'),
                              'statement': ('What will be printed?\n<code>print(10 // 4)</code>',
                                            'Ne yazdırılır?\n<code>print(10 // 4)</code>'),
                              'options': ['2', '2.5', '3', '4'],
                              'answer': 0,
                              'reason': ('// performs floor division, returning the largest whole number.',
                                         '// tam bölme yapar ve en büyük tam sayıyı döndürür.')},
                             {'title': ('03. Modulus', '03. Mod Alma (Modulus)'),
                              'statement': ('What will be printed?\n<code>print(17 % 5)</code>',
                                            'Ne yazdırılır?\n<code>print(17 % 5)</code>'),
                              'options': ['2', '3', '5', '17'],
                              'answer': 0,
                              'reason': ('The modulus operator (%) returns the remainder of the division.',
                                         'Mod operatörü (%) bölme işleminin kalanını döndürür.')},
                             {'title': ('04. Assignment', '04. Atama'),
                              'statement': ('What will be printed?\n<code>x = 5\nx += 3\nprint(x)</code>',
                                            'Ne yazdırılır?\n<code>x = 5\nx += 3\nprint(x)</code>'),
                              'options': ['5', '3', '8', '15'],
                              'answer': 2,
                              'reason': ('+= adds the right-hand value to the existing variable value.',
                                         '+= operatörü sağdaki değeri değişkenin mevcut değerine ekler.')},
                             {'title': ('05. Chained Comparison', '05. Zincirleme Karşılaştırma'),
                              'statement': ('Which expression evaluates to True?',
                                            'Hangi ifade True olarak değerlendirilir?'),
                              'options': ['10 < 5 < 20', '1 < 5 < 10', '7 > 9 > 2', '4 == 5 == 4'],
                              'answer': 1,
                              'reason': ('Python allows chained comparisons; 1 < 5 and 5 < 10 are both True.',
                                         'Python zincirleme karşılaştırmalara izin verir; 1 < 5 ve 5 < 10 '
                                         "ifadelerinin ikisi de True'dur.")},
                             {'title': ("06. 'is' Operator", "06. 'is' Operatörü"),
                              'statement': ('Which statement correctly describes the is operator?',
                                            'Hangi ifade is operatörünü doğru şekilde tanımlar?'),
                              'options': [('It compares the values of two objects.',
                                           'İki nesnenin değerlerini karşılaştırır.'),
                                          ('It compares the memory identity of two objects.',
                                           'İki nesnenin bellek kimliğini (identity) karşılaştırır.'),
                                          ('It checks whether a value exists in a collection.',
                                           'Bir değerin bir koleksiyonda olup olmadığını kontrol eder.'),
                                          ('It compares two strings alphabetically.',
                                           "İki string'i alfabetik olarak karşılaştırır.")],
                              'answer': 1,
                              'reason': ("'is' checks object identity (memory address), while '==' checks "
                                         'value equality.',
                                         "'is' nesne kimliğini (bellek adresini) kontrol eder; '==' ise "
                                         'değer eşitliğini kontrol eder.')},
                             {'title': ('07. Operator Precedence', '07. Operatör Önceliği'),
                              'statement': ('What will be printed?\n<code>print(2 + 3 * 4)</code>',
                                            'Ne yazdırılır?\n<code>print(2 + 3 * 4)</code>'),
                              'options': ['20', '14', '24', '10'],
                              'answer': 1,
                              'reason': ('Multiplication has higher precedence than addition in Python.',
                                         "Python'da çarpma işleminin önceliği toplamadan yüksektir.")},
                             {'title': ('08. Bonus: Right-Associativity',
                                        '08. Bonus: Sağdan Birleşme (Right-Associativity)'),
                              'statement': ('What will be printed?\n<code>print(2 ** 3 ** 2)</code>',
                                            'Ne yazdırılır?\n<code>print(2 ** 3 ** 2)</code>'),
                              'options': ['64', '512', '36', '729'],
                              'answer': 1,
                              'reason': ('The exponent operator (**) is right-associative: 2 ** (3 ** 2) = 2 '
                                         '** 9 = 512.',
                                         'Üs operatörü (**) sağdan birleşir: 2 ** (3 ** 2) = 2 ** 9 = '
                                         '512.')}]},
 'lists': {'unit': ('08. Lists Quiz', '08. Listeler Sınavı'),
           'code_style': 'block',
           'questions': [{'title': ('01. List Basics', '01. Liste Temelleri'),
                          'statement': ('Which statement about Python lists is TRUE?',
                                        'Python listeleri ile ilgili hangi ifade DOĞRUDUR?'),
                          'options': [('Lists cannot contain duplicate values.',
                                       'Listeler yinelenen değerler içeremez.'),
                                      ('Lists can only store one data type.',
                                       'Listeler yalnızca tek bir veri tipi saklayabilir.'),
                                      ('Lists are ordered and mutable collections.',
                                       'Listeler sıralı ve değiştirilebilir koleksiyonlardır.'),
                                      ('Lists are immutable after creation.',
                                       'Listeler oluşturulduktan sonra değiştirilemez.')],
                          'answer': 2,
                          'reason': ('Lists are ordered, mutable, and can store duplicate values as well as '
                                     'different data types.',
                                     'Listeler sıralıdır, değiştirilebilirdir; yinelenen değerleri ve farklı '
                                     'veri tiplerini saklayabilir.')},
                         {'title': ('02. Negative Indexing', '02. Negatif İndeksleme'),
                          'statement': ('What will be printed?\n'
                                        '<code>tools = ["VS_Code", "Git", "Docker", "Terminal"]\n'
                                        'print(tools[-2])</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>tools = ["VS_Code", "Git", "Docker", "Terminal"]\n'
                                        'print(tools[-2])</code>'),
                          'options': ['Git', 'Docker', 'Terminal', 'VS_Code'],
                          'answer': 1,
                          'reason': ('Negative indexing starts from the end; -1 is the last item, so -2 is '
                                     '"Docker".',
                                     'Negatif indeksleme sondan başlar; -1 son öğedir, dolayısıyla -2 '
                                     '"Docker"dır.')},
                         {'title': ('03. List Slicing', '03. Liste Dilimleme'),
                          'statement': ('What is the output?\n'
                                        '<code>items = ["A", "B", "C", "D", "E"]\n'
                                        'print(items[1:4])</code>',
                                        'Çıktı nedir?\n'
                                        '<code>items = ["A", "B", "C", "D", "E"]\n'
                                        'print(items[1:4])</code>'),
                          'options': ["['A', 'B', 'C', 'D']",
                                      "['B', 'C', 'D']",
                                      "['B', 'C', 'D', 'E']",
                                      "['C', 'D', 'E']"],
                          'answer': 1,
                          'reason': ('List slicing [1:4] includes the start index (1) but excludes the end '
                                     'index (4).',
                                     'Liste dilimleme [1:4], başlangıç indeksini (1) içerir ancak bitiş '
                                     'indeksini (4) içermez.')},
                         {'title': ('04. Appending', '04. Öğe Ekleme (append)'),
                          'statement': ('What will be the final list?\n'
                                        '<code>numbers = [10, 20, 30]\n'
                                        'numbers.append(40)\n'
                                        'print(numbers)</code>',
                                        'Listenin son hali ne olur?\n'
                                        '<code>numbers = [10, 20, 30]\n'
                                        'numbers.append(40)\n'
                                        'print(numbers)</code>'),
                          'options': ['[40, 10, 20, 30]', '[10, 20, 30]', '[10, 20, 30, 40]', '[10, 20, 40]'],
                          'answer': 2,
                          'reason': ('append() always adds a new item to the end of the list.',
                                     'append() her zaman listenin sonuna yeni bir öğe ekler.')},
                         {'title': ('05. Inserting', '05. Araya Ekleme (insert)'),
                          'statement': ('What will be printed?\n'
                                        '<code>letters = ["A", "B", "C"]\n'
                                        'letters.insert(1, "X")\n'
                                        'print(letters)</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>letters = ["A", "B", "C"]\n'
                                        'letters.insert(1, "X")\n'
                                        'print(letters)</code>'),
                          'options': ["['A', 'B', 'C', 'X']",
                                      "['A', 'X', 'B', 'C']",
                                      "['X', 'A', 'B', 'C']",
                                      "['A', 'B', 'X', 'C']"],
                          'answer': 1,
                          'reason': ('insert(1, "X") inserts the element before index 1.',
                                     'insert(1, "X"), öğeyi 1. indeksten önce ekler.')},
                         {'title': ('06. Sorting', '06. Sıralama'),
                          'statement': ('What will be printed?\n'
                                        '<code>nums = [3, 1, 2]\n'
                                        'nums.sort()\n'
                                        'print(nums)</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>nums = [3, 1, 2]\n'
                                        'nums.sort()\n'
                                        'print(nums)</code>'),
                          'options': ['[3, 2, 1]', '[1, 2, 3]', '[2, 3, 1]', '[3, 1, 2]'],
                          'answer': 1,
                          'reason': ('sort() rearranges the original list in ascending order.',
                                     'sort(), orijinal listeyi artan sırada yeniden düzenler.')},
                         {'title': ('07. Reference Logic', '07. Referans Mantığı'),
                          'statement': ('What will be printed?\n'
                                        '<code>a = [1, 2, 3]\n'
                                        'b = a\n'
                                        'b.append(4)\n'
                                        'print(a)</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>a = [1, 2, 3]\n'
                                        'b = a\n'
                                        'b.append(4)\n'
                                        'print(a)</code>'),
                          'options': ['[1, 2, 3]', '[1, 2, 3, 4]', '[4]', ('Error', 'Hata')],
                          'answer': 1,
                          'reason': ('b = a does not copy; both point to the same memory object.',
                                     'b = a kopyalama yapmaz; ikisi de bellekteki aynı nesneyi gösterir.')},
                         {'title': ('08. Copying Lists', '08. Liste Kopyalama'),
                          'statement': ('Which statement creates a new independent copy of a list?',
                                        'Hangi deyim listenin yeni ve bağımsız bir kopyasını oluşturur?'),
                          'options': ['copy = original',
                                      'copy = original.copy()',
                                      'copy = original is',
                                      'copy = original.append()'],
                          'answer': 1,
                          'reason': ('copy() creates a new list with the same elements.',
                                     'copy(), aynı öğelere sahip yeni bir liste oluşturur.')},
                         {'title': ('09. List Comprehension', '09. Liste Üreteci (List Comprehension)'),
                          'statement': ('Which list comprehension keeps only numbers greater than 50?',
                                        "Hangi liste üreteci yalnızca 50'den büyük sayıları tutar?"),
                          'options': ['[x for x in nums]',
                                      '[x if x > 50 for x in nums]',
                                      '[x for x in nums if x > 50]',
                                      '[x > 50 for x in nums]'],
                          'answer': 2,
                          'reason': ('Syntax: [expression for item in iterable if condition].',
                                     'Söz dizimi: [ifade for öğe in yinelenebilir if koşul].')},
                         {'title': ('10. Case-Sensitive Sorting', '10. Büyük/Küçük Harfe Duyarlı Sıralama'),
                          'statement': ('What will be printed?\n'
                                        '<code>names = ["Bob", "alice", "Charlie"]\n'
                                        'names.sort()\n'
                                        'print(names)</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>names = ["Bob", "alice", "Charlie"]\n'
                                        'names.sort()\n'
                                        'print(names)</code>'),
                          'options': ["['alice', 'Bob', 'Charlie']",
                                      "['Bob', 'Charlie', 'alice']",
                                      "['Charlie', 'Bob', 'alice']",
                                      "['alice', 'Charlie', 'Bob']"],
                          'answer': 1,
                          'reason': ('By default, sort() is case-sensitive: uppercase letters (ASCII) come '
                                     'before lowercase.',
                                     'sort() varsayılan olarak büyük/küçük harfe duyarlıdır: büyük harfler '
                                     '(ASCII) küçük harflerden önce gelir.')}]},
 'tuples': {'unit': ('09. Tuples Quiz', '09. Demetler (Tuple) Sınavı'),
            'code_style': 'block',
            'questions': [{'title': ('01. Tuple Basics', '01. Tuple Temelleri'),
                           'statement': ('Which statement about Python tuples is TRUE?',
                                         "Python tuple'ları ile ilgili hangi ifade DOĞRUDUR?"),
                           'options': [('Tuples are mutable collections.',
                                        "Tuple'lar değiştirilebilir koleksiyonlardır."),
                                       ('Tuples cannot contain duplicate values.',
                                        "Tuple'lar yinelenen değerler içeremez."),
                                       ('Tuples are ordered and immutable collections.',
                                        "Tuple'lar sıralı ve değiştirilemez koleksiyonlardır."),
                                       ('Tuples always store only one data type.',
                                        "Tuple'lar her zaman yalnızca tek bir veri tipi saklar.")],
                           'answer': 2,
                           'reason': ('Tuples are ordered, immutable, and can contain duplicate values as '
                                      'well as different data types.',
                                      "Tuple'lar sıralıdır, değiştirilemezdir; yinelenen değerleri ve farklı "
                                      'veri tiplerini içerebilir.')},
                          {'title': ('02. Single Element Tuple', '02. Tek Öğeli Tuple'),
                           'statement': ('Which statement correctly creates a tuple containing exactly one '
                                         'element?',
                                         "Hangi deyim tam olarak bir öğe içeren bir tuple'ı doğru şekilde "
                                         'oluşturur?'),
                           'options': ['item = ("Python")',
                                       'item = ("Python",)',
                                       'item = ("Python";)',
                                       'item = tuple("Python",)'],
                           'answer': 1,
                           'reason': ('A trailing comma is required to create a single-element tuple; '
                                      'otherwise, it is treated as a string.',
                                      'Tek öğeli bir tuple oluşturmak için sondaki virgül gereklidir; aksi '
                                      'halde değer bir string olarak ele alınır.')},
                          {'title': ('03. Indexing', '03. İndeksleme'),
                           'statement': ('What will be printed?\n'
                                         '<code>data = ("CPU", "RAM", "SSD", "GPU")\n'
                                         'print(data[-1])</code>',
                                         'Ne yazdırılır?\n'
                                         '<code>data = ("CPU", "RAM", "SSD", "GPU")\n'
                                         'print(data[-1])</code>'),
                           'options': ['CPU', 'RAM', 'SSD', 'GPU'],
                           'answer': 3,
                           'reason': ('Negative index -1 always refers to the last element of the '
                                      'collection.',
                                      '-1 negatif indeksi her zaman koleksiyonun son öğesini gösterir.')},
                          {'title': ('04. Slicing', '04. Dilimleme'),
                           'statement': ('What is the output?\n'
                                         '<code>values = (10, 20, 30, 40, 50)\n'
                                         'print(values[1:4])</code>',
                                         'Çıktı nedir?\n'
                                         '<code>values = (10, 20, 30, 40, 50)\n'
                                         'print(values[1:4])</code>'),
                           'options': ['(10, 20, 30)', '(20, 30, 40)', '(20, 30, 40, 50)', '(30, 40, 50)'],
                           'answer': 1,
                           'reason': ('Tuple slicing includes the start index but excludes the end index.',
                                      'Tuple dilimleme başlangıç indeksini içerir ancak bitiş indeksini '
                                      'içermez.')},
                          {'title': ('05. Immutability', '05. Değiştirilemezlik'),
                           'statement': ('Which statement about tuples is correct?',
                                         "Tuple'larla ilgili hangi ifade doğrudur?"),
                           'options': [('You can modify a tuple element directly.',
                                        'Bir tuple öğesini doğrudan değiştirebilirsiniz.'),
                                       ('Tuples can only be changed by converting them to a list first.',
                                        "Tuple'lar yalnızca önce listeye dönüştürülerek değiştirilebilir."),
                                       ('The append() method adds new items to a tuple.',
                                        "append() metodu tuple'a yeni öğe ekler."),
                                       ('Tuples support the remove() method.',
                                        "Tuple'lar remove() metodunu destekler.")],
                           'answer': 1,
                           'reason': ('Since tuples are immutable, the standard way to modify them is to '
                                      'cast them to a list.',
                                      "Tuple'lar değiştirilemez olduğundan, onları değiştirmenin standart "
                                      'yolu önce listeye dönüştürmektir.')},
                          {'title': ('06. Unpacking (*)', '06. Açma (Unpacking) (*)'),
                           'statement': ('What will be the value of extras?\n'
                                         '<code>device, version, *extras = ("Laptop", "v2.0", "Mouse", '
                                         '"Keyboard", "Monitor")</code>',
                                         'extras değişkeninin değeri ne olur?\n'
                                         '<code>device, version, *extras = ("Laptop", "v2.0", "Mouse", '
                                         '"Keyboard", "Monitor")</code>'),
                           'options': ["('Mouse', 'Keyboard', 'Monitor')",
                                       "['Mouse', 'Keyboard', 'Monitor']",
                                       "'Mouse'",
                                       "('Laptop', 'v2.0')"],
                           'answer': 1,
                           'reason': ('The asterisk (*) operator collects remaining items into a list.',
                                      'Yıldız (*) operatörü kalan öğeleri bir listede toplar.')},
                          {'title': ('07. Counting Elements', '07. Öğeleri Sayma'),
                           'statement': ('What will be printed?\n'
                                         '<code>numbers = (5, 8, 5, 12, 5)\n'
                                         'print(numbers.count(5))</code>',
                                         'Ne yazdırılır?\n'
                                         '<code>numbers = (5, 8, 5, 12, 5)\n'
                                         'print(numbers.count(5))</code>'),
                           'options': ['2', '3', '4', '5'],
                           'answer': 1,
                           'reason': ('The count() method returns the number of times a value appears in the '
                                      'tuple.',
                                      'count() metodu, bir değerin tuple içinde kaç kez geçtiğini '
                                      'döndürür.')},
                          {'title': ('08. Index Method', '08. index Metodu'),
                           'statement': ('Which method returns the index of the first occurrence of a value '
                                         'in a tuple?',
                                         'Hangi metot bir değerin tuple içindeki ilk geçtiği yerin indeksini '
                                         'döndürür?'),
                           'options': ['find()', 'search()', 'index()', 'position()'],
                           'answer': 2,
                           'reason': ('index() returns the position of the first occurrence; raises '
                                      'ValueError if not found.',
                                      'index() ilk geçtiği konumu döndürür; değer bulunamazsa ValueError '
                                      'oluşur.')}]},
 'sets': {'unit': ('10. Sets Quiz', '10. Kümeler (Set) Sınavı'),
          'code_style': 'block',
          'questions': [{'title': ('01. Set Basics', '01. Küme Temelleri'),
                         'statement': ('Which statement about Python sets is TRUE?',
                                       'Python kümeleri (set) ile ilgili hangi ifade DOĞRUDUR?'),
                         'options': [('Sets preserve duplicate values.',
                                      'Kümeler yinelenen değerleri korur.'),
                                     ('Sets are ordered and indexed.', 'Kümeler sıralıdır ve indekslenir.'),
                                     ('Sets automatically remove duplicate elements.',
                                      'Kümeler yinelenen öğeleri otomatik olarak kaldırır.'),
                                     ('Sets only store numbers.', 'Kümeler yalnızca sayıları saklar.')],
                         'answer': 2,
                         'reason': ('Sets contain only unique elements; any duplicates are automatically '
                                    'filtered out.',
                                    'Kümeler yalnızca benzersiz öğeler içerir; yinelenenler otomatik olarak '
                                    'elenir.')},
                        {'title': ('02. Uniqueness', '02. Benzersizlik'),
                         'statement': ('What will be printed?\n'
                                       '<code>numbers = {1, 2, 2, 3, 1}\n'
                                       'print(len(numbers))</code>',
                                       'Ne yazdırılır?\n'
                                       '<code>numbers = {1, 2, 2, 3, 1}\n'
                                       'print(len(numbers))</code>'),
                         'options': ['5', '4', '3', '2'],
                         'answer': 2,
                         'reason': ('Sets store unique values; {1, 2, 2, 3, 1} simplifies to {1, 2, 3}.',
                                    'Kümeler benzersiz değerleri saklar; {1, 2, 2, 3, 1} ifadesi {1, 2, 3} '
                                    'olarak sadeleşir.')},
                        {'title': ('03. Empty Set Creation', '03. Boş Küme Oluşturma'),
                         'statement': ('Which statement correctly creates an empty set?',
                                       'Hangi deyim boş bir küme oluşturur?'),
                         'options': ['empty = {}', 'empty = []', 'empty = ()', 'empty = set()'],
                         'answer': 3,
                         'reason': ('{} creates an empty dictionary, so you must use set() for an empty set.',
                                    '{} boş bir sözlük oluşturur; bu yüzden boş küme için set() '
                                    'kullanmalısınız.')},
                        {'title': ('04. Membership Check', '04. Üyelik Kontrolü'),
                         'statement': ('Which operation checks whether "Python" exists in a set?',
                                       'Hangi işlem "Python" değerinin kümede olup olmadığını kontrol eder?'),
                         'options': ['"Python" == my_set',
                                     '"Python" in my_set',
                                     'my_set["Python"]',
                                     'my_set.index("Python")'],
                         'answer': 1,
                         'reason': ("Sets are unindexed, so the 'in' operator is the standard membership "
                                    'check.',
                                    "Kümeler indekslenmez, bu yüzden standart üyelik kontrolü 'in' "
                                    'operatörüdür.')},
                        {'title': ('05. Safe Removal', '05. Güvenli Silme'),
                         'statement': ('Which method removes an element without raising an error if the '
                                       'element does not exist?',
                                       'Hangi metot, öğe yoksa hata vermeden öğeyi kümeden kaldırır?'),
                         'options': ['remove()', 'delete()', 'discard()', 'pop()'],
                         'answer': 2,
                         'reason': ("discard() is the safe method that doesn't raise errors for missing "
                                    'items.',
                                    'discard(), olmayan öğeler için hata vermeyen güvenli metottur.')},
                        {'title': ('06. Intersection (&)', '06. Kesişim (&)'),
                         'statement': ('What does the & operator return when used with two sets?',
                                       '& operatörü iki küme ile kullanıldığında ne döndürür?'),
                         'options': [('The union of both sets.', 'İki kümenin birleşimini.'),
                                     ('The elements that exist in both sets.',
                                      'Her iki kümede de bulunan öğeleri.'),
                                     ('The elements that exist only in the first set.',
                                      'Yalnızca ilk kümede bulunan öğeleri.'),
                                     ('A copy of the first set.', 'İlk kümenin bir kopyasını.')],
                         'answer': 1,
                         'reason': ('The & operator calculates the intersection of two sets.',
                                    '& operatörü iki kümenin kesişimini hesaplar.')},
                        {'title': '07. Frozenset',
                         'statement': ('Which statement about frozenset is TRUE?',
                                       'frozenset ile ilgili hangi ifade DOĞRUDUR?'),
                         'options': [('It allows elements to be added using add().',
                                      'add() ile öğe eklenmesine izin verir.'),
                                     ('It is an immutable version of a set.',
                                      'Bir kümenin (set) değiştirilemez sürümüdür.'),
                                     ('It supports indexing like a list.',
                                      'Bir liste gibi indekslemeyi destekler.'),
                                     ('It automatically sorts its elements.',
                                      'Öğelerini otomatik olarak sıralar.')],
                         'answer': 1,
                         'reason': ('frozenset is an immutable set type.',
                                    'frozenset, değiştirilemez bir küme tipidir.')},
                        {'title': ('08. Truthy Identity', '08. Truthy Kimliği'),
                         'statement': ('What will be printed?\n'
                                       '<code>values = {True, 1, False, 0}\n'
                                       'print(len(values))</code>',
                                       'Ne yazdırılır?\n'
                                       '<code>values = {True, 1, False, 0}\n'
                                       'print(len(values))</code>'),
                         'options': ['4', '3', '2', '1'],
                         'answer': 2,
                         'reason': ('True is 1, and False is 0. Duplicates are removed, leaving {True, '
                                    'False}.',
                                    "True değeri 1'e, False değeri 0'a eşittir. Yinelenenler elenir ve "
                                    'geriye {True, False} kalır.')},
                        {'title': '09. Bonus: Pop',
                         'statement': ('What will be printed?\n'
                                       '<code>items = {"A", "B", "C"}\n'
                                       'print(items.pop())</code>',
                                       'Ne yazdırılır?\n'
                                       '<code>items = {"A", "B", "C"}\n'
                                       'print(items.pop())</code>'),
                         'options': ['"A"',
                                     '"C"',
                                     ('A random element from the set', 'Kümeden rastgele bir öğe'),
                                     ('Error', 'Hata')],
                         'answer': 2,
                         'reason': ('Sets are unordered, so pop() removes an arbitrary item.',
                                    'Kümeler sırasız olduğundan pop() rastgele bir öğeyi kaldırır.')}]},
 'dictionaries': {'unit': ('11. Dictionaries Quiz', '11. Sözlükler (Dictionary) Sınavı'),
                  'code_style': 'block',
                  'questions': [{'title': ('01. Dict Basics', '01. Sözlük Temelleri'),
                                 'statement': ('Which statement about Python dictionaries is TRUE?',
                                               'Python sözlükleri ile ilgili hangi ifade DOĞRUDUR?'),
                                 'options': [('Dictionary keys can appear multiple times.',
                                              'Sözlük anahtarları birden fazla kez bulunabilir.'),
                                             ('Dictionaries are unordered and immutable.',
                                              'Sözlükler sırasız ve değiştirilemezdir.'),
                                             ('Dictionaries store data as key-value pairs.',
                                              'Sözlükler veriyi anahtar-değer çiftleri olarak saklar.'),
                                             ('Dictionaries can only use strings as keys.',
                                              'Sözlüklerde anahtar olarak yalnızca string kullanılabilir.')],
                                 'answer': 2,
                                 'reason': ('Dictionaries store unique key-value pairs; keys can be any '
                                            'immutable type, not just strings.',
                                            'Sözlükler benzersiz anahtar-değer çiftlerini saklar; anahtarlar '
                                            'yalnızca string değil, değiştirilemez herhangi bir tipte '
                                            'olabilir.')},
                                {'title': ('02. Unique Keys', '02. Benzersiz Anahtarlar'),
                                 'statement': ('What will be printed?\n'
                                               '<code>person = {"name": "Kubra", "name": "Alice"}\n'
                                               'print(person["name"])</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>person = {"name": "Kubra", "name": "Alice"}\n'
                                               'print(person["name"])</code>'),
                                 'options': ['Kubra', 'Alice', 'Kubra Alice', ('Error', 'Hata')],
                                 'answer': 1,
                                 'reason': ('Keys must be unique; a duplicate key definition overwrites the '
                                            'previous value.',
                                            'Anahtarlar benzersiz olmalıdır; aynı anahtarı tekrar tanımlamak '
                                            'önceki değerin üzerine yazar.')},
                                {'title': ('03. Safe Retrieval', '03. Güvenli Erişim'),
                                 'statement': ('Which method safely retrieves a value without raising an '
                                               'error if the key does not exist?',
                                               'Hangi metot, anahtar yoksa hata vermeden değeri güvenli '
                                               'şekilde getirir?'),
                                 'options': ['find()', 'search()', 'get()', 'lookup()'],
                                 'answer': 2,
                                 'reason': ('get() returns None instead of raising a KeyError if the key is '
                                            'missing.',
                                            'get(), anahtar yoksa KeyError vermek yerine None döndürür.')},
                                {'title': ('04. Missing Key', '04. Eksik Anahtar'),
                                 'statement': ('What will be printed?\n'
                                               '<code>student = {"name": "John", "age": 20}\n'
                                               'print(student.get("grade"))</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>student = {"name": "John", "age": 20}\n'
                                               'print(student.get("grade"))</code>'),
                                 'options': ['0', 'False', 'None', ('Error', 'Hata')],
                                 'answer': 2,
                                 'reason': ('If the key is not in the dictionary, get() returns None by '
                                            'default.',
                                            'Anahtar sözlükte yoksa get() varsayılan olarak None döndürür.')},
                                {'title': ('05. Items Method', '05. items Metodu'),
                                 'statement': ('Which method returns both keys and values together?',
                                               'Hangi metot anahtarları ve değerleri birlikte döndürür?'),
                                 'options': ['keys()', 'values()', 'items()', 'pairs()'],
                                 'answer': 2,
                                 'reason': ('items() provides view objects containing (key, value) tuples.',
                                            "items(), (anahtar, değer) tuple'larını içeren görünüm (view) "
                                            'nesneleri sağlar.')},
                                {'title': ('06. Updating Values', '06. Değerleri Güncelleme'),
                                 'statement': ('What will be printed?\n'
                                               '<code>car = {"brand": "Tesla", "year": 2025}\n'
                                               'car.update({"year": 2026})\n'
                                               'print(car["year"])</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>car = {"brand": "Tesla", "year": 2025}\n'
                                               'car.update({"year": 2026})\n'
                                               'print(car["year"])</code>'),
                                 'options': ['2025', '2026', 'Tesla', ('Error', 'Hata')],
                                 'answer': 1,
                                 'reason': ('update() adds new keys or updates the values of existing keys.',
                                            'update() yeni anahtarlar ekler veya mevcut anahtarların '
                                            'değerlerini günceller.')},
                                {'title': ('07. Pop Method', '07. pop Metodu'),
                                 'statement': ('What will be printed?\n'
                                               '<code>config = {"host": "localhost", "port": 5000}\n'
                                               'config.pop("host")\n'
                                               'print(config)</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>config = {"host": "localhost", "port": 5000}\n'
                                               'config.pop("host")\n'
                                               'print(config)</code>'),
                                 'options': ["{'host': 'localhost', 'port': 5000}",
                                             "{'port': 5000}",
                                             '{}',
                                             ('Error', 'Hata')],
                                 'answer': 1,
                                 'reason': ('pop(key) removes the key-value pair and modifies the dictionary '
                                            'in-place.',
                                            'pop(anahtar), anahtar-değer çiftini kaldırır ve sözlüğü yerinde '
                                            'değiştirir.')},
                                {'title': ('08. Reference Assignment', '08. Referans Ataması'),
                                 'statement': ('What will be printed?\n'
                                               '<code>a = {"x": 1}\n'
                                               'b = a\n'
                                               'b["x"] = 99\n'
                                               'print(a["x"])</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>a = {"x": 1}\n'
                                               'b = a\n'
                                               'b["x"] = 99\n'
                                               'print(a["x"])</code>'),
                                 'options': ['1', '99', '0', ('Error', 'Hata')],
                                 'answer': 1,
                                 'reason': ('b = a creates a reference; both variables point to the same '
                                            'object in memory.',
                                            'b = a bir referans oluşturur; iki değişken de bellekteki aynı '
                                            'nesneyi gösterir.')},
                                {'title': ('09. Bonus: Nested Dictionaries', '09. Bonus: İç İçe Sözlükler'),
                                 'statement': ('What will be printed?\n'
                                               '<code>network = {"server": {"ip": "192.168.1.10"}}\n'
                                               'print(network["server"]["ip"])</code>',
                                               'Ne yazdırılır?\n'
                                               '<code>network = {"server": {"ip": "192.168.1.10"}}\n'
                                               'print(network["server"]["ip"])</code>'),
                                 'options': ['"server"', '"ip"', '"192.168.1.10"', ('Error', 'Hata')],
                                 'answer': 2,
                                 'reason': ('Chain multiple keys in brackets to navigate into nested '
                                            'structures.',
                                            'İç içe yapılarda ilerlemek için köşeli parantezler içinde '
                                            'birden fazla anahtarı zincirleyin.')}]},
 'conditions': {'unit': ('12. Control Flow Quiz', '12. Koşul Yapıları (Akış Kontrolü) Sınavı'),
                'code_style': 'block',
                'questions': [{'title': ('01. Code Blocks', '01. Kod Blokları'),
                               'statement': ('Which statement about an if block in Python is TRUE?',
                                             "Python'daki bir if bloğu ile ilgili hangi ifade DOĞRUDUR?"),
                               'options': [('Curly braces {} define the block.',
                                            'Bloğu süslü parantezler {} tanımlar.'),
                                           ('Indentation defines the block.', 'Bloğu girintileme tanımlar.'),
                                           ('Every if statement must include an else.',
                                            'Her if deyimi bir else içermelidir.'),
                                           ('An if statement can only contain one line.',
                                            'Bir if deyimi yalnızca tek satır içerebilir.')],
                               'answer': 1,
                               'reason': ('Python relies on consistent indentation to define the scope of '
                                          'code blocks.',
                                          'Python, kod bloklarının kapsamını belirlemek için tutarlı '
                                          'girintilemeye dayanır.')},
                              {'title': ('02. Conditional Chain', '02. Koşul Zinciri'),
                               'statement': ('What will be printed?\n'
                                             '<code>x = 15\n'
                                             'if x > 10:\n'
                                             '    print("A")\n'
                                             'elif x > 5:\n'
                                             '    print("B")\n'
                                             'else:\n'
                                             '    print("C")</code>',
                                             'Ne yazdırılır?\n'
                                             '<code>x = 15\n'
                                             'if x > 10:\n'
                                             '    print("A")\n'
                                             'elif x > 5:\n'
                                             '    print("B")\n'
                                             'else:\n'
                                             '    print("C")</code>'),
                               'options': ['A', 'B', ('A then B', 'A, sonra B'), 'C'],
                               'answer': 0,
                               'reason': ('Python stops at the first true condition; "A" is executed, others '
                                          'are skipped.',
                                          'Python ilk doğru koşulda durur; "A" çalıştırılır, diğerleri '
                                          'atlanır.')},
                              {'title': ('03. Single-Line If', '03. Tek Satırlık If'),
                               'statement': ('Which of the following is a valid one-line if statement?',
                                             'Aşağıdakilerden hangisi geçerli bir tek satırlık if '
                                             'deyimidir?'),
                               'options': ['if x > 5 print("Hello")',
                                           'if x > 5: print("Hello")',
                                           'if (x > 5) then print("Hello")',
                                           'print("Hello") if x > 5:'],
                               'answer': 1,
                               'reason': ('A one-liner must include the colon (:) after the condition.',
                                          'Tek satırlık bir if deyiminde koşuldan sonra iki nokta (:) '
                                          'bulunmalıdır.')},
                              {'title': ('04. Ternary Operator', '04. Üçlü (Ternary) Operatör'),
                               'statement': ("Which expression correctly uses Python's ternary operator?",
                                             "Hangi ifade Python'un üçlü (ternary) operatörünü doğru "
                                             'kullanır?'),
                               'options': ['result = if age >= 18 "Adult" else "Minor"',
                                           'result = "Adult" if age >= 18 else "Minor"',
                                           'result = age >= 18 ? "Adult" : "Minor"',
                                           'if age >= 18: result = "Adult" else "Minor"'],
                               'answer': 1,
                               'reason': ('Ternary syntax: [true_val] if [condition] else [false_val].',
                                          'Ternary söz dizimi: [doğru_değer] if [koşul] else '
                                          '[yanlış_değer].')},
                              {'title': ('05. Operator Precedence', '05. Operatör Önceliği'),
                               'statement': ('Which logical operator has the highest precedence in Python?',
                                             "Python'da hangi mantıksal operatör en yüksek önceliğe "
                                             'sahiptir?'),
                               'options': ['or',
                                           'and',
                                           'not',
                                           ('All have the same precedence.', 'Hepsinin önceliği aynıdır.')],
                               'answer': 2,
                               'reason': ("Precedence order is: 'not' > 'and' > 'or'.",
                                          "Öncelik sırası: 'not' > 'and' > 'or'.")},
                              {'title': ('06. Logic Evaluation', '06. Mantık Değerlendirmesi'),
                               'statement': ('What will be printed?\n'
                                             '<code>x = False\n'
                                             'y = True\n'
                                             'print(not x and y)</code>',
                                             'Ne yazdırılır?\n'
                                             '<code>x = False\n'
                                             'y = True\n'
                                             'print(not x and y)</code>'),
                               'options': ['True', 'False', 'None', ('Error', 'Hata')],
                               'answer': 0,
                               'reason': ("'not x' becomes True; 'True and True' is True.",
                                          "'not x' True olur; 'True and True' ise True'dur.")},
                              {'title': ('07. Pass Statement', '07. pass Deyimi'),
                               'statement': ('What is the purpose of the pass statement?',
                                             'pass deyiminin amacı nedir?'),
                               'options': [('It ends the program immediately.',
                                            'Programı hemen sonlandırır.'),
                                           ('It skips the current loop iteration.',
                                            'Mevcut döngü turunu atlar.'),
                                           ('It acts as a placeholder for an empty code block.',
                                            'Boş bir kod bloğu için yer tutucu görevi görür.'),
                                           ('It ignores all syntax errors.',
                                            'Tüm söz dizimi hatalarını yok sayar.')],
                               'answer': 2,
                               'reason': ('pass is a null operation; useful when syntactically a block is '
                                          'required but no action is needed.',
                                          'pass hiçbir şey yapmayan bir işlemdir; söz dizimi gereği bir blok '
                                          'gerektiğinde ama herhangi bir işlem gerekmediğinde '
                                          'kullanışlıdır.')},
                              {'title': ('08. Indentation Error', '08. Girintileme Hatası'),
                               'statement': ('What will happen when this code is executed?\n'
                                             '<code>debug = True\n'
                                             'if debug:\n'
                                             '</code>',
                                             'Bu kod çalıştırıldığında ne olur?\n'
                                             '<code>debug = True\n'
                                             'if debug:\n'
                                             '</code>'),
                               'options': [('The program prints True.', 'Program True yazdırır.'),
                                           ('Nothing happens.', 'Hiçbir şey olmaz.'),
                                           ('A syntax error occurs.', 'Söz dizimi hatası oluşur.'),
                                           ('Python automatically adds pass.',
                                            'Python otomatik olarak pass ekler.')],
                               'answer': 2,
                               'reason': ("An 'if' block cannot be empty; an indentation error will occur.",
                                          "Bir 'if' bloğu boş olamaz; girintileme hatası oluşur.")},
                              {'title': '09. Bonus: Falsy/Truthy',
                               'statement': ('Which value causes the following if statement to execute its '
                                             'block?\n'
                                             '<code>if value:\n'
                                             '    print("Executed")</code>',
                                             'Hangi değer, aşağıdaki if deyiminin bloğunu çalıştırır?\n'
                                             '<code>if value:\n'
                                             '    print("Executed")</code>'),
                               'options': ['0', '""', '[]', '"Python"'],
                               'answer': 3,
                               'reason': ('Non-empty strings are truthy; numbers (0), empty strings, and '
                                          'empty lists are falsy.',
                                          "Boş olmayan string'ler truthy'dir; sayılar (0), boş string'ler ve "
                                          "boş listeler falsy'dir.")}]},
 'loops': {'unit': ('13. Loops & Match Quiz', '13. Döngüler ve Match Sınavı'),
           'code_style': 'block',
           'questions': [{'title': '01. Match-Case',
                          'statement': ('Which statement about the match-case statement is TRUE?',
                                        'match-case deyimi ile ilgili hangi ifade DOĞRUDUR?'),
                          'options': [('It was introduced in Python 2.',
                                       "Python 2'de kullanıma sunulmuştur."),
                                      ('It can only compare numbers.',
                                       'Yalnızca sayıları karşılaştırabilir.'),
                                      ('It provides an alternative to long if-elif chains.',
                                       'Uzun if-elif zincirlerine alternatif sağlar.'),
                                      ('It replaces for loops.', 'for döngülerinin yerini alır.')],
                          'answer': 2,
                          'reason': ('match-case (Python 3.10+) provides cleaner syntax for complex '
                                     'conditional branching.',
                                     'match-case (Python 3.10+), karmaşık koşullu dallanmalar için daha '
                                     'temiz bir söz dizimi sunar.')},
                         {'title': ('02. Match Logic', '02. Match Mantığı'),
                          'statement': ('What will be printed?\n'
                                        '<code>status = 404\n'
                                        'match status:\n'
                                        '    case 200: print("OK")\n'
                                        '    case 404: print("Not Found")\n'
                                        '    case _: print("Unknown")</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>status = 404\n'
                                        'match status:\n'
                                        '    case 200: print("OK")\n'
                                        '    case 404: print("Not Found")\n'
                                        '    case _: print("Unknown")</code>'),
                          'options': ['OK', '404', 'Not Found', 'Unknown'],
                          'answer': 2,
                          'reason': ('The code matches 404 and executes the corresponding block.',
                                     'Kod 404 değerini eşleştirir ve ilgili bloğu çalıştırır.')},
                         {'title': ('03. While Loops', '03. While Döngüleri'),
                          'statement': ('Which statement about a while loop is TRUE?',
                                        'while döngüsü ile ilgili hangi ifade DOĞRUDUR?'),
                          'options': [('It always runs exactly once.',
                                       'Her zaman tam olarak bir kez çalışır.'),
                                      ('It repeats while its condition remains True.',
                                       'Koşulu True olduğu sürece tekrarlanır.'),
                                      ('It only works with numbers.', 'Yalnızca sayılarla çalışır.'),
                                      ('It automatically stops after 10 iterations.',
                                       '10 turdan sonra otomatik olarak durur.')],
                          'answer': 1,
                          'reason': ('While loops are condition-controlled, running as long as the '
                                     'expression is True.',
                                     'While döngüleri koşul kontrollüdür; ifade True olduğu sürece '
                                     'çalışır.')},
                         {'title': ('04. Break Statement', '04. Break Deyimi'),
                          'statement': ('What is the main purpose of the break statement?',
                                        'break deyiminin temel amacı nedir?'),
                          'options': [('Skip the current iteration.', 'Mevcut turu atlamak.'),
                                      ('End the current loop immediately.',
                                       'Mevcut döngüyü hemen sonlandırmak.'),
                                      ('Restart the loop.', 'Döngüyü yeniden başlatmak.'),
                                      ('Pause the program.', 'Programı duraklatmak.')],
                          'answer': 1,
                          'reason': ('break completely terminates the innermost loop.',
                                     'break, en içteki döngüyü tamamen sonlandırır.')},
                         {'title': ('05. Continue Statement', '05. Continue Deyimi'),
                          'statement': ('What is the main purpose of the continue statement?',
                                        'continue deyiminin temel amacı nedir?'),
                          'options': [('End the loop.', 'Döngüyü bitirmek.'),
                                      ('Skip the current iteration and continue.',
                                       'Mevcut turu atlayıp devam etmek.'),
                                      ('Repeat the current iteration.', 'Mevcut turu tekrarlamak.'),
                                      ('Exit the program.', 'Programdan çıkmak.')],
                          'answer': 1,
                          'reason': ('continue abandons the remaining code in the loop body and jumps to the '
                                     'next iteration.',
                                     'continue, döngü gövdesinde kalan kodu bırakır ve bir sonraki tura '
                                     'geçer.')},
                         {'title': ('06. For-Else Structure', '06. For-Else Yapısı'),
                          'statement': ('What will be printed?\n'
                                        '<code>for i in range(1, 6):\n'
                                        '    if i == 3: break\n'
                                        'else: print("Finished")\n'
                                        'print("Done")</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>for i in range(1, 6):\n'
                                        '    if i == 3: break\n'
                                        'else: print("Finished")\n'
                                        'print("Done")</code>'),
                          'options': ['Finished, Done', 'Done', 'Finished', ('Nothing', 'Hiçbir şey')],
                          'answer': 1,
                          'reason': ("The 'else' block runs only if the loop completes without 'break'.",
                                     "'else' bloğu yalnızca döngü 'break' ile kesilmeden tamamlanırsa "
                                     'çalışır.')},
                         {'title': ('07. Range Function', '07. Range Fonksiyonu'),
                          'statement': ('What values are produced by range(2, 8, 2)?',
                                        'range(2, 8, 2) hangi değerleri üretir?'),
                          'options': ['2, 4, 6', '2, 4, 6, 8', '1, 3, 5, 7', '2, 3, 4, 5, 6, 7'],
                          'answer': 0,
                          'reason': ('The stop value 8 is exclusive; it counts by 2 starting from 2.',
                                     "Bitiş değeri olan 8 dâhil değildir; 2'den başlayarak ikişer ikişer "
                                     'sayar.')},
                         {'title': ('08. Nested Loops', '08. İç İçe Döngüler'),
                          'statement': ('How many times will "Hi" be printed?\n'
                                        '<code>for i in range(2):\n'
                                        '    for j in range(3):\n'
                                        '        print("Hi")</code>',
                                        '"Hi" kaç kez yazdırılır?\n'
                                        '<code>for i in range(2):\n'
                                        '    for j in range(3):\n'
                                        '        print("Hi")</code>'),
                          'options': ['2', '3', '5', '6'],
                          'answer': 3,
                          'reason': ('Total iterations = outer (2) × inner (3) = 6.',
                                     "Toplam tur sayısı = dıştaki (2) × içteki (3) = 6'dır.")},
                         {'title': ('09. Pass Statement', '09. Pass Deyimi'),
                          'statement': ('What is the purpose of the pass statement inside a loop?',
                                        'Bir döngü içindeki pass deyiminin amacı nedir?'),
                          'options': [('It exits the loop immediately.', 'Döngüden hemen çıkar.'),
                                      ('It skips all remaining iterations.', 'Kalan tüm turları atlar.'),
                                      ('It acts as a placeholder.', 'Yer tutucu görevi görür.'),
                                      ('It pauses the loop.', 'Döngüyü duraklatır.')],
                          'answer': 2,
                          'reason': ('pass is a syntactic null-operation, often used as a placeholder during '
                                     'development.',
                                     'pass, söz dizimi gereği var olan boş bir işlemdir; geliştirme '
                                     'sırasında genellikle yer tutucu olarak kullanılır.')},
                         {'title': '10. Bonus: Continue',
                          'statement': ('What will be printed?\n'
                                        '<code>for i in range(3):\n'
                                        '    if i == 1: continue\n'
                                        '    print(i)</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>for i in range(3):\n'
                                        '    if i == 1: continue\n'
                                        '    print(i)</code>'),
                          'options': ['0, 1, 2', '1, 2', '0, 2', '2'],
                          'answer': 2,
                          'reason': ("When i=1, the loop hits 'continue', skipping print for that iteration.",
                                     "i=1 olduğunda döngü 'continue' ile karşılaşır ve o tur için print "
                                     'atlanır.')}]},
 'functions': {'unit': ('14. Functions Quiz', '14. Fonksiyonlar Sınavı'),
               'code_style': 'block',
               'questions': [{'title': ('01. Function Purpose', '01. Fonksiyonun Amacı'),
                              'statement': ('What is the main purpose of a function in Python?',
                                            "Python'da bir fonksiyonun temel amacı nedir?"),
                              'options': [('To create variables.', 'Değişken oluşturmak.'),
                                          ('To organize reusable blocks of code.',
                                           'Yeniden kullanılabilir kod bloklarını düzenlemek.'),
                                          ('To store multiple values.', 'Birden fazla değer saklamak.'),
                                          ('To replace loops.', 'Döngülerin yerini almak.')],
                              'answer': 1,
                              'reason': ('Functions promote code reuse and modularity by grouping logic '
                                         'together.',
                                         'Fonksiyonlar, mantığı bir araya getirerek kodun yeniden '
                                         'kullanımını ve modülerliği teşvik eder.')},
                             {'title': ('02. Param vs Argument', '02. Parametre ve Argüman'),
                              'statement': ('What is the difference between a parameter and an argument?',
                                            'Parametre ile argüman arasındaki fark nedir?'),
                              'options': [('There is no difference.', 'Aralarında fark yoktur.'),
                                          ('Reversed definitions.', 'Tanımlar ters çevrilmiştir.'),
                                          ('Correct definitions.', 'Doğru tanımlar.'),
                                          ('Parameters only exist in lambdas.',
                                           "Parametreler yalnızca lambda'larda bulunur.")],
                              'answer': 2,
                              'reason': ('Parameters are placeholders (definition), Arguments are the real '
                                         'data (call).',
                                         'Parametreler yer tutuculardır (tanım); argümanlar ise gerçek '
                                         'verilerdir (çağrı).')},
                             {'title': ('03. Return Values', '03. Dönüş Değerleri'),
                              'statement': ('What will be printed?\n'
                                            '<code>def greet(name):\n'
                                            '    return f"Hello {name}"\n'
                                            'print(greet("Kubra"))</code>',
                                            'Ne yazdırılır?\n'
                                            '<code>def greet(name):\n'
                                            '    return f"Hello {name}"\n'
                                            'print(greet("Kubra"))</code>'),
                              'options': ['Hello', 'Hello Kubra', 'name', ('Error', 'Hata')],
                              'answer': 1,
                              'reason': ('The function returns the formatted string based on the input '
                                         'argument.',
                                         "Fonksiyon, verilen argümana göre biçimlendirilmiş string'i "
                                         'döndürür.')},
                             {'title': '04. *args',
                              'statement': ('What data type does *args collect its values into?',
                                            '*args değerlerini hangi veri tipinde toplar?'),
                              'options': [('List', 'Liste'),
                                          ('Dictionary', 'Sözlük'),
                                          'Tuple',
                                          ('Set', 'Küme')],
                              'answer': 2,
                              'reason': ('*args is used to pack arbitrary positional arguments into a tuple.',
                                         '*args, rastgele sayıdaki konumsal argümanları bir tuple içinde '
                                         'paketlemek için kullanılır.')},
                             {'title': '05. **kwargs',
                              'statement': ('What data type does **kwargs collect its values into?',
                                            '**kwargs değerlerini hangi veri tipinde toplar?'),
                              'options': [('List', 'Liste'),
                                          ('Dictionary', 'Sözlük'),
                                          'Tuple',
                                          ('Set', 'Küme')],
                              'answer': 1,
                              'reason': ('**kwargs collects arbitrary keyword arguments into a dictionary.',
                                         '**kwargs, rastgele sayıdaki anahtar kelime argümanlarını bir '
                                         'sözlükte toplar.')},
                             {'title': ('06. Argument Unpacking', '06. Argüman Açma (Unpacking)'),
                              'statement': ('What will be printed?\n'
                                            '<code>def multiply(a, b): return a * b\n'
                                            'values = [3, 4]\n'
                                            'print(multiply(*values))</code>',
                                            'Ne yazdırılır?\n'
                                            '<code>def multiply(a, b): return a * b\n'
                                            'values = [3, 4]\n'
                                            'print(multiply(*values))</code>'),
                              'options': [('Error', 'Hata'), '[3, 4]', '7', '12'],
                              'answer': 3,
                              'reason': ('The * operator unpacks the list elements as individual function '
                                         'arguments.',
                                         '* operatörü liste öğelerini fonksiyonun ayrı ayrı argümanları '
                                         'olarak açar.')},
                             {'title': ('07. Recursion', '07. Özyineleme (Recursion)'),
                              'statement': ('Which statement about recursion is TRUE?',
                                            'Özyineleme ile ilgili hangi ifade DOĞRUDUR?'),
                              'options': [('A recursive function cannot call itself.',
                                           'Özyinelemeli bir fonksiyon kendini çağıramaz.'),
                                          ('Every recursive function must have a base case.',
                                           'Her özyinelemeli fonksiyonun bir taban durumu (base case) '
                                           'olmalıdır.'),
                                          ('Recursion only works with lists.',
                                           'Özyineleme yalnızca listelerle çalışır.'),
                                          ('Recursive functions cannot return values.',
                                           'Özyinelemeli fonksiyonlar değer döndüremez.')],
                              'answer': 1,
                              'reason': ('Without a base case, recursion leads to infinite calls and a '
                                         'StackOverflow.',
                                         'Taban durumu olmayan özyineleme sonsuz çağrılara ve yığın '
                                         'taşmasına (stack overflow) yol açar.')},
                             {'title': ('08. Lambda Functions', '08. Lambda Fonksiyonları'),
                              'statement': ('What is the purpose of a lambda function?',
                                            'Lambda fonksiyonunun amacı nedir?'),
                              'options': [('To define multi-line functions.',
                                           'Çok satırlı fonksiyonlar tanımlamak.'),
                                          ('To create anonymous single-expression functions.',
                                           'Anonim, tek ifadelik fonksiyonlar oluşturmak.'),
                                          ('To replace classes.', 'Sınıfların yerini almak.'),
                                          ('To declare global variables.', 'Global değişkenler tanımlamak.')],
                              'answer': 1,
                              'reason': ('Lambdas are small, anonymous functions defined in a single line.',
                                         "Lambda'lar tek satırda tanımlanan küçük, anonim fonksiyonlardır.")},
                             {'title': ('09. Decorators', '09. Dekoratörler'),
                              'statement': ('Which statement about decorators is TRUE?',
                                            'Dekoratörlerle ilgili hangi ifade DOĞRUDUR?'),
                              'options': [('They change Python syntax.',
                                           'Python söz dizimini değiştirirler.'),
                                          ('They extend behavior cleanly.',
                                           'Davranışı temiz bir şekilde genişletirler.'),
                                          ('They only work with classes.', 'Yalnızca sınıflarla çalışırlar.'),
                                          ('They replace return.', 'return deyiminin yerini alırlar.')],
                              'answer': 1,
                              'reason': ('Decorators act as wrappers around functions to augment their '
                                         'functionality.',
                                         'Dekoratörler, fonksiyonların işlevselliğini artırmak için onları '
                                         'saran sarmalayıcılar gibi çalışır.')},
                             {'title': ('10. Scope (Nonlocal)', '10. Kapsam (Nonlocal)'),
                              'statement': ('Which keyword allows a nested function to modify a variable '
                                            'defined in its enclosing function?',
                                            'Hangi anahtar kelime, iç içe bir fonksiyonun kendini çevreleyen '
                                            'fonksiyonda tanımlı bir değişkeni değiştirmesine izin verir?'),
                              'options': ['global', 'outer', 'nonlocal', 'local'],
                              'answer': 2,
                              'reason': ("nonlocal allows access to the parent function's scope, not the "
                                         'global scope.',
                                         'nonlocal, global kapsama değil, üst fonksiyonun kapsamına erişime '
                                         'izin verir.')},
                             {'title': '11. Bonus: Global',
                              'statement': ('Which keyword allows a function to modify a variable defined at '
                                            'the module (global) level?',
                                            'Hangi anahtar kelime, bir fonksiyonun modül (global) düzeyinde '
                                            'tanımlı bir değişkeni değiştirmesine izin verir?'),
                              'options': ['public', 'global', 'static', 'nonlocal'],
                              'answer': 1,
                              'reason': ("The 'global' keyword explicitly links the variable inside the "
                                         'function to the module-level scope.',
                                         "'global' anahtar kelimesi, fonksiyonun içindeki değişkeni modül "
                                         'düzeyindeki kapsama açıkça bağlar.')}]},
 'sequences': {'unit': ('15. Lists & Range Quiz', '15. Liste ve Range Sınavı'),
               'code_style': 'block',
               'questions': [{'title': ('01. Range Type', '01. Range Tipi'),
                              'statement': ('What is the data type returned by the range() function?',
                                            'range() fonksiyonunun döndürdüğü veri tipi nedir?'),
                              'options': ['list', 'tuple', 'range', 'set'],
                              'answer': 2,
                              'reason': ("Python's range() returns an immutable 'range' object, which is "
                                         'memory-efficient.',
                                         "Python'un range() fonksiyonu, bellek açısından verimli olan, "
                                         "değiştirilemez bir 'range' nesnesi döndürür.")},
                             {'title': ('02. Range Output', '02. Range Çıktısı'),
                              'statement': ('What will be printed?\n<code>print(list(range(2, 9, 2)))</code>',
                                            'Ne yazdırılır?\n<code>print(list(range(2, 9, 2)))</code>'),
                              'options': ['[2, 4, 6, 8]',
                                          '[2, 4, 6, 8, 10]',
                                          '[2, 3, 4, 5, 6, 7, 8]',
                                          '[0, 2, 4, 6, 8]'],
                              'answer': 0,
                              'reason': ('range(2, 9, 2) starts at 2 and steps by 2, stopping before 9.',
                                         "range(2, 9, 2) 2'den başlar, ikişer ikişer ilerler ve 9'dan önce "
                                         'durur.')},
                             {'title': ('03. Range Indexing', '03. Range İndeksleme'),
                              'statement': ('What will be printed?\n'
                                            '<code>numbers = range(0, 10, 2)\n'
                                            'print(numbers[3])</code>',
                                            'Ne yazdırılır?\n'
                                            '<code>numbers = range(0, 10, 2)\n'
                                            'print(numbers[3])</code>'),
                              'options': ['3', '4', '6', '8'],
                              'answer': 2,
                              'reason': ('The sequence is [0, 2, 4, 6, 8]. Index 3 corresponds to the value '
                                         '6.',
                                         'Dizi [0, 2, 4, 6, 8] şeklindedir. 3. indeks 6 değerine karşılık '
                                         'gelir.')},
                             {'title': ('04. Membership in Range', '04. Range İçinde Üyelik'),
                              'statement': ('What will be printed?\n'
                                            '<code>numbers = range(0, 10, 2)\n'
                                            'print(7 in numbers)</code>',
                                            'Ne yazdırılır?\n'
                                            '<code>numbers = range(0, 10, 2)\n'
                                            'print(7 in numbers)</code>'),
                              'options': ['True', 'False', '7', ('Error', 'Hata')],
                              'answer': 1,
                              'reason': ('The range only contains even numbers: {0, 2, 4, 6, 8}. 7 is not '
                                         'present.',
                                         'Range yalnızca çift sayıları içerir: {0, 2, 4, 6, 8}. 7 bunların '
                                         'arasında yoktur.')},
                             {'title': ('05. List Pop', '05. Liste Pop'),
                              'statement': ('Which list method removes and returns the element at a '
                                            'specified index?',
                                            'Hangi liste metodu belirtilen indeksteki öğeyi kaldırır ve '
                                            'döndürür?'),
                              'options': ['remove()', 'delete()', 'pop()', 'discard()'],
                              'answer': 2,
                              'reason': ('pop(i) removes the item at index i and returns it.',
                                         'pop(i), i indeksindeki öğeyi kaldırır ve döndürür.')},
                             {'title': ('06. List Remove', '06. Liste Remove'),
                              'statement': ('What will be printed?\n'
                                            '<code>cars = ["Ford", "Volvo", "BMW", "Volvo"]\n'
                                            'cars.remove("Volvo")\n'
                                            'print(cars)</code>',
                                            'Ne yazdırılır?\n'
                                            '<code>cars = ["Ford", "Volvo", "BMW", "Volvo"]\n'
                                            'cars.remove("Volvo")\n'
                                            'print(cars)</code>'),
                              'options': ['["Ford", "BMW"]',
                                          '["Ford", "Volvo", "BMW"]',
                                          '["Ford", "BMW", "Volvo"]',
                                          '["Ford", "Volvo"]'],
                              'answer': 2,
                              'reason': ('remove() deletes ONLY the first occurrence of the provided value.',
                                         'remove() verilen değerin YALNIZCA ilk geçtiği yeri siler.')}]},
 'iterators_modules': {'unit': ('16. Iterators & Modules Quiz', '16. Yineleyiciler ve Modüller Sınavı'),
                       'code_style': 'block',
                       'questions': [{'title': ('01. Iterator Basics', '01. Yineleyici (Iterator) Temelleri'),
                                      'statement': ('Which statement correctly describes an iterator?',
                                                    'Hangi ifade bir yineleyiciyi (iterator) doğru şekilde '
                                                    'tanımlar?'),
                                      'options': [('It stores data permanently.',
                                                   'Veriyi kalıcı olarak saklar.'),
                                                  ('It produces values one at a time.',
                                                   'Değerleri tek tek üretir.'),
                                                  ('It can only be created from lists.',
                                                   'Yalnızca listelerden oluşturulabilir.'),
                                                  ('It is another name for a function.',
                                                   'Fonksiyonun başka bir adıdır.')],
                                      'answer': 1,
                                      'reason': ('Iterators are objects that implement the iterator '
                                                 'protocol, allowing sequential access.',
                                                 'Yineleyiciler, yineleyici protokolünü uygulayan ve sıralı '
                                                 'erişime izin veren nesnelerdir.')},
                                     {'title': ('02. Next Method', '02. next Metodu'),
                                      'statement': ('What will be printed?\n'
                                                    '<code>letters = iter("ABC")\n'
                                                    'print(next(letters))</code>',
                                                    'Ne yazdırılır?\n'
                                                    '<code>letters = iter("ABC")\n'
                                                    'print(next(letters))</code>'),
                                      'options': ['ABC', 'A', 'B', ('Error', 'Hata')],
                                      'answer': 1,
                                      'reason': ('next() returns the first item in the iterator sequence.',
                                                 'next(), yineleyici dizisindeki ilk öğeyi döndürür.')},
                                     {'title': ('03. Iterator Exhaustion', '03. Yineleyicinin Tükenmesi'),
                                      'statement': ('What happens if next() is called after an iterator has '
                                                    'no remaining elements?',
                                                    'Bir yineleyicide kalan öğe yokken next() çağrılırsa ne '
                                                    'olur?'),
                                      'options': [('It returns None.', 'None döndürür.'),
                                                  ('It starts over.', 'Baştan başlar.'),
                                                  ('It raises a StopIteration exception.',
                                                   'StopIteration istisnası oluşturur.'),
                                                  ('It returns False.', 'False döndürür.')],
                                      'answer': 2,
                                      'reason': ('StopIteration signals the end of the iteration cycle.',
                                                 'StopIteration, yineleme döngüsünün sona erdiğini '
                                                 'bildirir.')},
                                     {'title': ('04. Custom Iterator', '04. Özel Yineleyici'),
                                      'statement': ('Which two special methods are required when creating a '
                                                    'custom iterator class?',
                                                    'Özel bir yineleyici sınıfı oluştururken hangi iki özel '
                                                    'metot gereklidir?'),
                                      'options': ['__init__() and __call__()',
                                                  '__iter__() and __next__()',
                                                  '__len__() and __str__()',
                                                  '__enter__() and __exit__()'],
                                      'answer': 1,
                                      'reason': ('__iter__ provides the iterator object, and __next__ '
                                                 'fetches the next value.',
                                                 '__iter__ yineleyici nesnesini sağlar, __next__ ise sonraki '
                                                 'değeri getirir.')},
                                     {'title': ('05. Python Modules', '05. Python Modülleri'),
                                      'statement': ('What is the main purpose of a Python module?',
                                                    'Bir Python modülünün temel amacı nedir?'),
                                      'options': [('To repeat same code.', 'Aynı kodu tekrarlamak.'),
                                                  ('To organize reusable code.',
                                                   'Yeniden kullanılabilir kodu düzenlemek.'),
                                                  ('To replace functions.', 'Fonksiyonların yerini almak.'),
                                                  ('To create variables.', 'Değişken oluşturmak.')],
                                      'answer': 1,
                                      'reason': ('Modules provide a way to compartmentalize code for reuse '
                                                 'and organization.',
                                                 'Modüller, kodu yeniden kullanım ve düzen için bölümlere '
                                                 'ayırmanın bir yolunu sunar.')},
                                     {'title': ('06. Import Aliasing', '06. İçe Aktarmada Takma Ad (Alias)'),
                                      'statement': ('Which statement correctly imports the math module using '
                                                    'the alias m?',
                                                    'Hangi deyim math modülünü m takma adıyla doğru şekilde '
                                                    'içe aktarır?'),
                                      'options': ['import math as m',
                                                  'alias math = m',
                                                  'from math import m',
                                                  'import m from math'],
                                      'answer': 0,
                                      'reason': ("The 'as' keyword is the standard Python syntax for "
                                                 'aliasing imports.',
                                                 "'as' anahtar kelimesi, içe aktarmalarda takma ad vermek "
                                                 'için kullanılan standart Python söz dizimidir.')},
                                     {'title': ('07. Inspecting Modules', '07. Modülleri İnceleme'),
                                      'statement': ('Which built-in function returns a list of the available '
                                                    'attributes and methods of a module?',
                                                    'Hangi yerleşik fonksiyon bir modülün kullanılabilir '
                                                    'öznitelik ve metotlarının listesini döndürür?'),
                                      'options': ['help()', 'dir()', 'vars()', 'list()'],
                                      'answer': 1,
                                      'reason': ("dir() provides a detailed list of names within a module's "
                                                 'scope.',
                                                 'dir(), bir modülün kapsamındaki isimlerin ayrıntılı bir '
                                                 'listesini verir.')},
                                     {'title': ('08. Bonus: Partial Import', '08. Bonus: Kısmi İçe Aktarma'),
                                      'statement': ('Which import statement allows you to use sqrt(16) '
                                                    'without writing math.sqrt(16)?',
                                                    'Hangi içe aktarma deyimi, math.sqrt(16) yazmadan '
                                                    'sqrt(16) kullanmanıza izin verir?'),
                                      'options': ['import math',
                                                  'from math import sqrt',
                                                  'import sqrt',
                                                  'from sqrt import math'],
                                      'answer': 1,
                                      'reason': ("Specific imports via 'from ... import ...' load functions "
                                                 'directly into the current namespace.',
                                                 "'from ... import ...' ile yapılan belirli içe aktarmalar, "
                                                 'fonksiyonları doğrudan mevcut isim alanına yükler.')}]},
 'datetime_math_json': {'unit': ('17. Standard Libraries Quiz', '17. Standart Kütüphaneler Sınavı'),
                        'code_style': 'block',
                        'questions': [{'title': ('01. Date & Time', '01. Tarih ve Saat'),
                                       'statement': ('Which module is used to work with dates and times in '
                                                     'Python?',
                                                     "Python'da tarih ve saatlerle çalışmak için hangi modül "
                                                     'kullanılır?'),
                                       'options': ['calendar', 'time', 'datetime', 'date'],
                                       'answer': 2,
                                       'reason': ('The datetime module contains the most robust set of '
                                                  'classes for date/time manipulation.',
                                                  'datetime modülü, tarih/saat işlemleri için en kapsamlı '
                                                  'sınıf kümesini içerir.')},
                                      {'title': ('02. Datetime Attribute', '02. Datetime Özniteliği'),
                                       'statement': ('What does the following code return?\n'
                                                     '<code>today = datetime.datetime.now()\n'
                                                     'print(today.year)</code>',
                                                     'Aşağıdaki kod ne döndürür?\n'
                                                     '<code>today = datetime.datetime.now()\n'
                                                     'print(today.year)</code>'),
                                       'options': [('The current month', 'Geçerli ay'),
                                                   ('The current day', 'Geçerli gün'),
                                                   ('The current year', 'Geçerli yıl'),
                                                   ('The current hour', 'Geçerli saat')],
                                       'answer': 2,
                                       'reason': ('The .year attribute extracts the integer year value from '
                                                  'the datetime object.',
                                                  '.year özniteliği, datetime nesnesinden tam sayı olarak '
                                                  'yıl değerini alır.')},
                                      {'title': ('03. Formatting', '03. Biçimlendirme'),
                                       'statement': ('Which method converts a datetime object into a '
                                                     'formatted string?',
                                                     'Hangi metot bir datetime nesnesini biçimlendirilmiş '
                                                     "bir string'e dönüştürür?"),
                                       'options': ['format()', 'strftime()', 'strptime()', 'convert()'],
                                       'answer': 1,
                                       'reason': ('strftime (String Format Time) turns datetime objects into '
                                                  'human-readable strings.',
                                                  'strftime (String Format Time), datetime nesnelerini '
                                                  "insanların okuyabileceği string'lere çevirir.")},
                                      {'title': ('04. Math Operations', '04. Matematik İşlemleri'),
                                       'statement': ('Which function returns the square root of a number?',
                                                     'Hangi fonksiyon bir sayının karekökünü döndürür?'),
                                       'options': ['pow()', 'math.root()', 'math.sqrt()', 'sqrt()'],
                                       'answer': 2,
                                       'reason': ('math.sqrt() is the standard way to calculate square roots '
                                                  "in Python's math library.",
                                                  "math.sqrt(), Python'un math kütüphanesinde karekök "
                                                  'hesaplamanın standart yoludur.')},
                                      {'title': ('05. Ceil Method', '05. Ceil Metodu'),
                                       'statement': ('What is the output of: '
                                                     '<code>print(math.ceil(4.2))</code>?',
                                                     'Şunun çıktısı nedir: '
                                                     '<code>print(math.ceil(4.2))</code>?'),
                                       'options': ['4', '4.2', '5', ('Error', 'Hata')],
                                       'answer': 2,
                                       'reason': ('math.ceil() rounds any decimal value up to the next '
                                                  'integer.',
                                                  'math.ceil(), herhangi bir ondalıklı değeri bir üst tam '
                                                  'sayıya yuvarlar.')},
                                      {'title': ('06. JSON String to Dict', "06. JSON String'inden Sözlüğe"),
                                       'statement': ('Which function converts a JSON string into a Python '
                                                     'dictionary?',
                                                     "Hangi fonksiyon bir JSON string'ini Python sözlüğüne "
                                                     'dönüştürür?'),
                                       'options': ['json.dumps()',
                                                   'json.loads()',
                                                   'json.load()',
                                                   'json.parse()'],
                                       'answer': 1,
                                       'reason': ('json.loads (Load String) is used to deserialize JSON '
                                                  'strings.',
                                                  "json.loads (Load String), JSON string'lerini Python "
                                                  'nesnelerine dönüştürmek (deserialize) için kullanılır.')},
                                      {'title': ('07. Object to JSON', "07. Nesneden JSON'a"),
                                       'statement': ('Which function converts a Python object into a '
                                                     'JSON-formatted string?',
                                                     'Hangi fonksiyon bir Python nesnesini JSON biçimli bir '
                                                     "string'e dönüştürür?"),
                                       'options': ['json.dumps()',
                                                   'json.loads()',
                                                   'json.export()',
                                                   'json.stringify()'],
                                       'answer': 0,
                                       'reason': ('json.dumps (Dump String) serializes Python objects to '
                                                  'JSON strings.',
                                                  'json.dumps (Dump String), Python nesnelerini JSON '
                                                  "string'lerine dönüştürür (serialize).")},
                                      {'title': ('08. JSON Indent', '08. JSON Girintisi'),
                                       'statement': ('What is the purpose of the indent parameter in '
                                                     'json.dumps()?',
                                                     'json.dumps() içindeki indent parametresinin amacı '
                                                     'nedir?'),
                                       'options': [('It encrypts the JSON.', "JSON'u şifreler."),
                                                   ('It reduces file size.', 'Dosya boyutunu azaltır.'),
                                                   ('It improves readability.', 'Okunabilirliği artırır.'),
                                                   ('It removes keys.', 'Anahtarları kaldırır.')],
                                       'answer': 2,
                                       'reason': ('indent adds pretty-printing (newlines and spacing) to the '
                                                  'output.',
                                                  'indent, çıktıya düzenli biçimlendirme (satır sonları ve '
                                                  'boşluklar) ekler.')},
                                      {'title': '09. Bonus: Pi',
                                       'statement': ('Which constant represents the mathematical value π '
                                                     '(pi)?',
                                                     'Hangi sabit π (pi) matematiksel değerini temsil eder?'),
                                       'options': ['math.pi', 'math.PI', 'math.constant_pi', 'pi()'],
                                       'answer': 0,
                                       'reason': ('math.pi is the standard IEEE 754 approximation of π.',
                                                  'math.pi, π sayısının standart IEEE 754 yaklaşımıdır.')}]},
 'regex': {'unit': ('18. Regular Expressions Quiz', '18. Düzenli İfadeler (RegEx) Sınavı'),
           'code_style': 'block',
           'questions': [{'title': ('01. Regex Module', '01. Regex Modülü'),
                          'statement': ('Which Python module is used for working with regular expressions?',
                                        'Düzenli ifadelerle çalışmak için hangi Python modülü kullanılır?'),
                          'options': ['regex', 're', 'pattern', 'match'],
                          'answer': 1,
                          'reason': ("Python's built-in 're' module is the standard library for working with "
                                     'regular expressions.',
                                     "Python'un dahili 're' modülü, düzenli ifadelerle işlem yapmak için "
                                     'standart kütüphanedir.')},
                         {'title': ('02. Find All', '02. Tümünü Bulma'),
                          'statement': ('Which function returns a list of all matches found in a string?',
                                        'Hangi fonksiyon bir string içinde bulunan tüm eşleşmelerin '
                                        'listesini döndürür?'),
                          'options': ['re.search()', 're.match()', 're.findall()', 're.sub()'],
                          'answer': 2,
                          'reason': ('re.findall() scans the whole string and returns all matches as a list.',
                                     're.findall() tüm dizgiyi tarar ve eşleşmeleri liste olarak döndürür.')},
                         {'title': ('03. Substitution', '03. Değiştirme (Substitution)'),
                          'statement': ('Which function replaces matching text with another value?',
                                        'Hangi fonksiyon eşleşen metni başka bir değerle değiştirir?'),
                          'options': ['re.split()', 're.findall()', 're.search()', 're.sub()'],
                          'answer': 3,
                          'reason': ('re.sub (Substitute) replaces the matching parts with a new value.',
                                     're.sub (Substitute) eşleşen kısımları yeni değerle değiştirir.')},
                         {'title': ('04. Pattern Matching', '04. Desen Eşleştirme'),
                          'statement': ('What will be printed?\n'
                                        '<code>import re\n'
                                        'text = "The rain in Spain"\n'
                                        'print(re.findall("ai", text))</code>',
                                        'Ne yazdırılır?\n'
                                        '<code>import re\n'
                                        'text = "The rain in Spain"\n'
                                        'print(re.findall("ai", text))</code>'),
                          'options': ["['ai']", "['ai', 'ai']", "['rain', 'Spain']", '[]'],
                          'answer': 1,
                          'reason': ('The sequence "ai" appears in both "rain" and "Spain".',
                                     '"ai" dizisi hem "rain" hem de "Spain" kelimelerinde geçmektedir.')},
                         {'title': ('05. Digit Metacharacter', '05. Rakam Meta Karakteri'),
                          'statement': ('What does the metacharacter \\d match?',
                                        '\\d meta karakteri neyi eşleştirir?'),
                          'options': [('Any letter', 'Herhangi bir harfi'),
                                      ('Any whitespace', 'Herhangi bir boşluk karakterini'),
                                      ('Any digit (0-9)', 'Herhangi bir rakamı (0-9)'),
                                      ('Any punctuation', 'Herhangi bir noktalama işaretini')],
                          'answer': 2,
                          'reason': ('\\d (digit) matches any number character from 0 to 9.',
                                     '\\d (digit) karakteri 0 ile 9 arasındaki sayıları yakalar.')},
                         {'title': ('06. Whitespace Metacharacter', '06. Boşluk Meta Karakteri'),
                          'statement': ('What does the metacharacter \\s match?',
                                        '\\s meta karakteri neyi eşleştirir?'),
                          'options': [('Any digit', 'Herhangi bir rakamı'),
                                      ('Any uppercase', 'Herhangi bir büyük harfi'),
                                      ('Any whitespace', 'Herhangi bir boşluk karakterini'),
                                      ('Any punctuation', 'Herhangi bir noktalama işaretini')],
                          'answer': 2,
                          'reason': ('\\s (space) covers spaces, tabs and line-break characters.',
                                     '\\s (space) boşluk, tab ve satır sonu karakterlerini kapsar.')},
                         {'title': ('07. Match Objects', '07. Match Nesneleri'),
                          'statement': ('Which method returns the matched text from a Match object?',
                                        'Hangi metot, bir Match nesnesinden eşleşen metni döndürür?'),
                          'options': ['span()', 'group()', 'string()', 'start()'],
                          'answer': 1,
                          'reason': ('group() returns the matched substring.',
                                     'group() eşleşen alt dizgiyi döndürür.')},
                         {'title': ('08. Anchors', '08. Çapalar (Anchors)'),
                          'statement': ('What does the following pattern check? <code>r"^The.*Spain$"</code>',
                                        'Aşağıdaki desen neyi kontrol eder? <code>r"^The.*Spain$"</code>'),
                          'options': [('Contains "The"', '"The" içerir'),
                                      ('Starts with The, ends with Spain', 'The ile başlar, Spain ile biter'),
                                      ('Only numbers', 'Yalnızca sayılar'),
                                      ('Exactly one word', 'Tam olarak tek bir kelime')],
                          'answer': 1,
                          'reason': ('^ marks the start and $ marks the end. .* covers any characters in '
                                     'between.',
                                     '^ başlangıcı, $ bitişi temsil eder. .* ise aradaki her türlü karakteri '
                                     'kapsar.')},
                         {'title': ('09. Bonus: Quantifiers', '09. Bonus: Niceleyiciler (Quantifiers)'),
                          'statement': ('Which metacharacter matches one or more occurrences of the '
                                        'preceding character?',
                                        'Hangi meta karakter kendinden önceki karakterin bir veya daha fazla '
                                        'tekrarını eşleştirir?'),
                          'options': ['*', '+', '?', '{}'],
                          'answer': 1,
                          'reason': ('+ matches one or more occurrences, while * matches zero or more.',
                                     '+ en az bir, * ise sıfır veya daha fazla eşleşme arar.')}]},
 'pip_exceptions': {'unit': ('19. PIP & Error Handling Quiz', '19. PIP ve Hata Yönetimi Sınavı'),
                    'code_style': 'block',
                    'questions': [{'title': ('01. PIP Purpose', "01. PIP'in Amacı"),
                                   'statement': ('What is the primary purpose of PIP?',
                                                 "PIP'in temel amacı nedir?"),
                                   'options': [('To write Python code.', 'Python kodu yazmak.'),
                                               ('To install and manage Python packages.',
                                                'Python paketlerini yüklemek ve yönetmek.'),
                                               ('To debug Python programs.',
                                                'Python programlarında hata ayıklamak.'),
                                               ('To create virtual environments.',
                                                'Sanal ortamlar oluşturmak.')],
                                   'answer': 1,
                                   'reason': ('PIP (Pip Installs Packages) is the package installer for '
                                              'Python.',
                                              'PIP (Pip Installs Packages), Python için paket '
                                              'yükleyicisidir.')},
                                  {'title': ('02. Installing Packages', '02. Paket Yükleme'),
                                   'statement': ('Which command installs a package named requests?',
                                                 'Hangi komut requests adlı paketi yükler?'),
                                   'options': ['pip add requests',
                                               'pip install requests',
                                               'python install requests',
                                               'pip get requests'],
                                   'answer': 1,
                                   'reason': ('Standard syntax for installing dependencies is <code>pip '
                                              'install [package]</code>.',
                                              'Bağımlılıkları yüklemenin standart söz dizimi <code>pip '
                                              'install [package]</code> şeklindedir.')},
                                  {'title': ('03. Requirements File', '03. Requirements Dosyası'),
                                   'statement': ('Which command generates a requirements.txt file?',
                                                 'Hangi komut bir requirements.txt dosyası oluşturur?'),
                                   'options': ['pip list',
                                               'pip export',
                                               'pip freeze > requirements.txt',
                                               'pip save requirements.txt'],
                                   'answer': 2,
                                   'reason': ('<code>pip freeze</code> shows all installed versions, '
                                              'redirecting to a text file saves them for reproduction.',
                                              '<code>pip freeze</code> yüklü tüm sürümleri gösterir; bunu '
                                              'bir metin dosyasına yönlendirmek, aynı ortamı yeniden '
                                              'kurabilmek için sürümleri kaydeder.')},
                                  {'title': ('04. Exception Cleanup', '04. İstisna Sonrası Temizlik'),
                                   'statement': ('Which block is always executed, whether an exception '
                                                 'occurs or not?',
                                                 'Bir istisna (exception) oluşsa da oluşmasa da her zaman '
                                                 'hangi blok çalıştırılır?'),
                                   'options': ['try', 'except', 'else', 'finally'],
                                   'answer': 3,
                                   'reason': ('The <code>finally</code> block ensures resources (files, '
                                              'sockets) are released no matter what.',
                                              '<code>finally</code> bloğu, ne olursa olsun kaynakların '
                                              '(dosyalar, soketler) serbest bırakılmasını sağlar.')},
                                  {'title': ('05. Else in Try', '05. Try İçinde Else'),
                                   'statement': ('When is the else block of a try statement executed?',
                                                 'Bir try deyiminin else bloğu ne zaman çalıştırılır?'),
                                   'options': [('Only if exception occurs.', 'Yalnızca istisna oluşursa.'),
                                               ('Only if success.', 'Yalnızca işlem başarılı olursa.'),
                                               ('Before the try.', "try'dan önce."),
                                               ('It always executes.', 'Her zaman çalışır.')],
                                   'answer': 1,
                                   'reason': ('The <code>else</code> block is for logic that should only run '
                                              'if the operation succeeded.',
                                              '<code>else</code> bloğu, yalnızca işlem başarılı olduğunda '
                                              'çalışması gereken mantık içindir.')},
                                  {'title': ('06. Raise Statement', '06. Raise Deyimi'),
                                   'statement': ('What is the purpose of the raise statement?',
                                                 'raise deyiminin amacı nedir?'),
                                   'options': [('To ignore exception.', 'İstisnayı yok saymak.'),
                                               ('To raise manually.', 'Elle istisna oluşturmak.'),
                                               ('To stop a loop.', 'Bir döngüyü durdurmak.'),
                                               ('To import.', 'İçe aktarma yapmak.')],
                                   'answer': 1,
                                   'reason': ('Use <code>raise</code> to signal errors when application '
                                              'logic constraints are violated.',
                                              'Uygulama mantığının kısıtları ihlal edildiğinde hata '
                                              'bildirmek için <code>raise</code> kullanın.')},
                                  {'title': ('07. Math Exception', '07. Matematik İstisnası'),
                                   'statement': ('Which exception is raised when attempting to divide by '
                                                 'zero?',
                                                 'Sıfıra bölmeye çalışıldığında hangi istisna oluşur?'),
                                   'options': ['ValueError',
                                               'TypeError',
                                               'ZeroDivisionError',
                                               'ArithmeticError'],
                                   'answer': 2,
                                   'reason': ('<code>ZeroDivisionError</code> is specific to division '
                                              'operations where the divisor is 0.',
                                              '<code>ZeroDivisionError</code>, bölenin 0 olduğu bölme '
                                              'işlemlerine özgüdür.')},
                                  {'title': ('08. With Statement', '08. With Deyimi'),
                                   'statement': ('What is the main advantage of using with open() instead of '
                                                 'open()?',
                                                 'open() yerine with open() kullanmanın temel avantajı '
                                                 'nedir?'),
                                   'options': [('Faster.', 'Daha hızlı.'),
                                               ('Auto-close.', 'Otomatik kapatma.'),
                                               ('Syntax safety.', 'Söz dizimi güvenliği.'),
                                               ('Auto-encryption.', 'Otomatik şifreleme.')],
                                   'answer': 1,
                                   'reason': ('The <code>with</code> statement is a context manager ensuring '
                                              'resource release, avoiding file leaks.',
                                              '<code>with</code> deyimi, kaynakların serbest bırakılmasını '
                                              'güvence altına alan bir bağlam yöneticisidir (context '
                                              'manager) ve dosya sızıntılarını önler.')},
                                  {'title': ('09. Execution Logic', '09. Çalışma Mantığı'),
                                   'statement': ('What will be printed?\n'
                                                 '<code>try: print(10 / 2)\n'
                                                 'except ZeroDivisionError: print("Error")\n'
                                                 'else: print("Success")\n'
                                                 'finally: print("Done")</code>',
                                                 'Ne yazdırılır?\n'
                                                 '<code>try: print(10 / 2)\n'
                                                 'except ZeroDivisionError: print("Error")\n'
                                                 'else: print("Success")\n'
                                                 'finally: print("Done")</code>'),
                                   'options': ['5.0, Done',
                                               '5.0, Success, Done',
                                               'Success, Done',
                                               'Error, Done'],
                                   'answer': 1,
                                   'reason': ('Since 10/2 is valid, <code>else</code> triggers. '
                                              '<code>finally</code> always triggers.',
                                              '10/2 geçerli bir işlem olduğu için <code>else</code> çalışır. '
                                              '<code>finally</code> ise her zaman çalışır.')},
                                  {'title': ('10. Bonus: Invalid Values', '10. Bonus: Geçersiz Değerler'),
                                   'statement': ('Which exception is most appropriate for signaling that a '
                                                 'function received an invalid value?',
                                                 'Bir fonksiyonun geçersiz bir değer aldığını bildirmek için '
                                                 'hangi istisna en uygundur?'),
                                   'options': ['TypeError', 'ValueError', 'ImportError', 'NameError'],
                                   'answer': 1,
                                   'reason': ('<code>ValueError</code> indicates the argument has the '
                                              'correct type (e.g., int) but wrong range (e.g., -5).',
                                              '<code>ValueError</code>, argümanın tipinin doğru (ör. int) '
                                              'ama aralığının yanlış (ör. -5) olduğunu belirtir.')}]},
 'string_formatting': {'unit': ('20. F-Strings & Formatting Quiz', '20. F-String ve Biçimlendirme Sınavı'),
                       'code_style': 'block',
                       'questions': [{'title': ('01. F-String Prefix', '01. F-String Öneki'),
                                      'statement': ('Which prefix is used to create an f-string in Python?',
                                                    "Python'da f-string oluşturmak için hangi önek "
                                                    'kullanılır?'),
                                      'options': ['s', 'f', 'r', 't'],
                                      'answer': 1,
                                      'reason': ('F-strings (Formatted String Literals) are prefixed with an '
                                                 "'f' or 'F'.",
                                                 "F-string'ler (Formatted String Literals) başına 'f' veya "
                                                 "'F' eklenerek yazılır.")},
                                     {'title': ('02. Expression Evaluation', '02. İfade Değerlendirme'),
                                      'statement': ('What will be printed?\n'
                                                    '<code>price = 50\n'
                                                    'print(f"Total: {price + 10}")</code>',
                                                    'Ne yazdırılır?\n'
                                                    '<code>price = 50\n'
                                                    'print(f"Total: {price + 10}")</code>'),
                                      'options': ['Total: price + 10',
                                                  'Total: 60',
                                                  'Total: {60}',
                                                  ('Error', 'Hata')],
                                      'answer': 1,
                                      'reason': ('F-strings evaluate expressions enclosed in curly braces at '
                                                 'runtime.',
                                                 "F-string'ler süslü parantezler içindeki ifadeleri çalışma "
                                                 'zamanında hesaplar.')},
                                     {'title': ('03. Float Formatting', '03. Ondalıklı Sayı Biçimlendirme'),
                                      'statement': ('Which formatting specifier displays a floating-point '
                                                    'number with exactly two decimal places?',
                                                    'Hangi biçim belirteci, ondalıklı bir sayıyı tam olarak '
                                                    'iki ondalık basamakla gösterir?'),
                                      'options': [':,', ':.2f', ':.2%', ':b'],
                                      'answer': 1,
                                      'reason': ("The '.2f' format rounds and displays floats to two decimal "
                                                 'places.',
                                                 "'.2f' biçimi, ondalıklı sayıları yuvarlar ve iki ondalık "
                                                 'basamakla gösterir.')},
                                     {'title': ('04. Comma Separator', '04. Virgül Ayırıcı'),
                                      'statement': ('What does the format specifier <code>:,</code> do?',
                                                    '<code>:,</code> biçim belirteci ne yapar?'),
                                      'options': [('To Hex', 'Onaltılığa çevirir'),
                                                  ('Add thousands separator', 'Binlik ayırıcı ekler'),
                                                  ('Round to Int', 'Tam sayıya yuvarlar'),
                                                  ('To Binary', 'İkiliye çevirir')],
                                      'answer': 1,
                                      'reason': ('The comma is a standard thousands separator in large '
                                                 'numbers.',
                                                 'Virgül, büyük sayılarda standart binlik ayırıcıdır.')},
                                     {'title': ('05. Percentage Format', '05. Yüzde Biçimi'),
                                      'statement': ('Output of: <code>ratio = 0.75; '
                                                    'print(f"{ratio:.0%}")</code>',
                                                    'Şunun çıktısı nedir: <code>ratio = 0.75; '
                                                    'print(f"{ratio:.0%}")</code>'),
                                      'options': ['0.75%', '75%', '750%', '0%'],
                                      'answer': 1,
                                      'reason': ("The '%' symbol converts the value to a percentage "
                                                 'automatically.',
                                                 "'%' sembolü değeri otomatik olarak yüzdeye dönüştürür.")},
                                     {'title': ('06. .format() Named Args',
                                                '06. .format() ile İsimli Argümanlar'),
                                      'statement': ('Which statement correctly uses the .format() method '
                                                    'with named arguments?',
                                                    'Hangi ifade .format() metodunu isimli argümanlarla '
                                                    'doğru şekilde kullanır?'),
                                      'options': [('Position-based syntax error',
                                                   'Konum tabanlı söz dizimi hatası'),
                                                  ('Correct naming', 'Doğru adlandırma'),
                                                  ('Index-based', 'İndeks tabanlı'),
                                                  ('Invalid argument pass', 'Geçersiz argüman aktarımı')],
                                      'answer': 1,
                                      'reason': ('Placeholders in curly braces must match the keyword '
                                                 'argument names.',
                                                 'Süslü parantezlerdeki yer tutucular, anahtar kelime '
                                                 'argümanlarının isimleriyle eşleşmelidir.')},
                                     {'title': ('07. Conditional Logic', '07. Koşullu Mantık'),
                                      'statement': ('What will be printed? <code>name = "Kubra"; score = 92; '
                                                    'print(f"{name} {\'passed\' if score >= 50 else '
                                                    '\'failed\'}")</code>',
                                                    'Ne yazdırılır? <code>name = "Kubra"; score = 92; '
                                                    'print(f"{name} {\'passed\' if score >= 50 else '
                                                    '\'failed\'}")</code>'),
                                      'options': ['Kubra failed',
                                                  'Kubra passed',
                                                  'passed Kubra',
                                                  ('Error', 'Hata')],
                                      'answer': 1,
                                      'reason': ('F-strings support inline conditional expressions (ternary '
                                                 'operators).',
                                                 "F-string'ler satır içi koşullu ifadeleri (ternary "
                                                 'operatörleri) destekler.')},
                                     {'title': ('08. Bonus: Binary', '08. Bonus: İkili (Binary) Biçim'),
                                      'statement': ('Which formatting option displays the integer 42 as a '
                                                    'binary number?',
                                                    'Hangi biçim seçeneği 42 tam sayısını ikili (binary) '
                                                    'sayı olarak gösterir?'),
                                      'options': [':x', ':b', ':%', ':,'],
                                      'answer': 1,
                                      'reason': ("The ':b' formatter converts integers to binary "
                                                 'representation.',
                                                 "':b' biçimlendiricisi tam sayıları ikili gösterime "
                                                 'dönüştürür.')}]},
 'none_input_venv': {'unit': ('21. None, Input & Venv Quiz', '21. None, Input ve Venv Sınavı'),
                     'code_style': 'block',
                     'questions': [{'title': ('01. Checking None', '01. None Kontrolü'),
                                    'statement': ('Which statement correctly checks whether a variable has '
                                                  'no value (None)?',
                                                  'Hangi deyim bir değişkenin değersiz (None) olup '
                                                  'olmadığını doğru şekilde kontrol eder?'),
                                    'options': ['value == None',
                                                'value is None',
                                                'value = None',
                                                'None(value)'],
                                    'answer': 1,
                                    'reason': ('None is a singleton in Python; use the <code>is</code> '
                                               'operator for identity comparisons.',
                                               "None, Python'da tekil (singleton) bir nesnedir; kimlik "
                                               'karşılaştırmaları için <code>is</code> operatörünü '
                                               'kullanın.')},
                                   {'title': ('02. Falsy Nature of None', "02. None'ın Falsy Doğası"),
                                    'statement': ('What is the result of <code>bool(None)</code>?',
                                                  '<code>bool(None)</code> ifadesinin sonucu nedir?'),
                                    'options': ['True', '1', 'False', 'None'],
                                    'answer': 2,
                                    'reason': ("None is considered a falsy value in Python's boolean "
                                               'evaluation rules.',
                                               "None, Python'un mantıksal değerlendirme kurallarında falsy "
                                               'bir değer kabul edilir.')},
                                   {'title': ('03. Implicit Return', '03. Örtük Dönüş Değeri'),
                                    'statement': ('What does a Python function return if it has no explicit '
                                                  'return statement?',
                                                  'Açık bir return deyimi olmayan bir Python fonksiyonu ne '
                                                  'döndürür?'),
                                    'options': ['False', '0', ('An empty string', 'Boş bir string'), 'None'],
                                    'answer': 3,
                                    'reason': ('Functions implicitly return <code>None</code> if execution '
                                               'finishes without reaching a <code>return</code>.',
                                               'Fonksiyonların çalışması <code>return</code> ifadesine '
                                               'ulaşmadan biterse, fonksiyon örtük olarak <code>None</code> '
                                               'döndürür.')},
                                   {'title': ('04. Input Function', '04. Input Fonksiyonu'),
                                    'statement': ('What is the data type of a value returned by '
                                                  '<code>input()</code>?',
                                                  '<code>input()</code> fonksiyonunun döndürdüğü değerin '
                                                  'veri tipi nedir?'),
                                    'options': ['int',
                                                'float',
                                                'str',
                                                ('Dynamic based on input', 'Girdiye göre değişir')],
                                    'answer': 2,
                                    'reason': ('<code>input()</code> always returns data as a '
                                               '<code>str</code> object.',
                                               '<code>input()</code> veriyi her zaman bir <code>str</code> '
                                               'nesnesi olarak döndürür.')},
                                   {'title': ('05. Conversion Errors', '05. Dönüşüm Hataları'),
                                    'statement': ('Which exception is commonly caught when converting '
                                                  'invalid input with <code>int()</code>?',
                                                  'Geçersiz bir girdi <code>int()</code> ile dönüştürülürken '
                                                  'genellikle hangi istisna yakalanır?'),
                                    'options': ['TypeError', 'ImportError', 'ValueError', 'IndexError'],
                                    'answer': 2,
                                    'reason': ('<code>ValueError</code> occurs if the provided string '
                                               "doesn't represent a valid number.",
                                               '<code>ValueError</code>, verilen string geçerli bir sayıyı '
                                               'temsil etmiyorsa oluşur.')},
                                   {'title': ('06. Virtual Environments', '06. Sanal Ortamlar'),
                                    'statement': ('What is the main purpose of a virtual environment (venv)?',
                                                  'Sanal ortamın (venv) temel amacı nedir?'),
                                    'options': [('Faster execution', 'Daha hızlı çalışma'),
                                                ('Isolation', 'İzolasyon'),
                                                ('Replace interpreter', 'Yorumlayıcıyı değiştirme'),
                                                ('Auto-update', 'Otomatik güncelleme')],
                                    'answer': 1,
                                    'reason': ('<code>venv</code> prevents package conflicts between '
                                               'different projects by creating local isolated directories.',
                                               '<code>venv</code>, yerel ve yalıtılmış klasörler oluşturarak '
                                               'farklı projeler arasındaki paket çakışmalarını önler.')},
                                   {'title': ('07. Venv Creation', '07. Venv Oluşturma'),
                                    'statement': ('Which command creates a new virtual environment named '
                                                  'myenv?',
                                                  'Hangi komut myenv adında yeni bir sanal ortam oluşturur?'),
                                    'options': ['python create',
                                                'python -m venv',
                                                'pip create',
                                                'venv install'],
                                    'answer': 1,
                                    'reason': ('<code>python -m venv</code> is the standard module-based '
                                               'approach for creating virtual environments.',
                                               '<code>python -m venv</code>, sanal ortam oluşturmak için '
                                               'standart modül tabanlı yöntemdir.')},
                                   {'title': ('08. Safe Input Handling', '08. Güvenli Girdi Yönetimi'),
                                    'statement': ('Why use try-except during type conversion of user input?',
                                                  'Kullanıcı girdisini dönüştürürken neden try-except '
                                                  'kullanılır?'),
                                    'options': [('Speed', 'Hız'),
                                                ('Auto-conversion', 'Otomatik dönüşüm'),
                                                ('Stability', 'Kararlılık'),
                                                ('Avoid input', 'Girdiden kaçınma')],
                                    'answer': 2,
                                    'reason': ("Graceful error handling ensures user-provided data doesn't "
                                               'break the application flow.',
                                               'Hataları düzgün yönetmek, kullanıcının verdiği verinin '
                                               'uygulama akışını bozmamasını sağlar.')},
                                   {'title': ('09. Bonus: Deactivation', '09. Bonus: Devre Dışı Bırakma'),
                                    'statement': ('Which command deactivates the currently active virtual '
                                                  'environment?',
                                                  'Hangi komut o anda etkin olan sanal ortamı devre dışı '
                                                  'bırakır?'),
                                    'options': ['exit', 'deactivate', 'pip deactivate', 'venv off'],
                                    'answer': 1,
                                    'reason': ('The <code>deactivate</code> shell command resets the PATH '
                                               'variable and restores the global interpreter.',
                                               '<code>deactivate</code> kabuk komutu PATH değişkenini '
                                               'sıfırlar ve genel (global) yorumlayıcıyı geri yükler.')}]},
 'oop': {'unit': ('22. OOP: Classes & Objects Quiz',
                  '22. Nesne Yönelimli Programlama: Sınıflar ve Nesneler Sınavı'),
         'code_style': 'block',
         'questions': [{'title': ('01. Class Purpose', '01. Sınıfın Amacı'),
                        'statement': ('What is the main purpose of a class in Python?',
                                      "Python'da bir sınıfın (class) temel amacı nedir?"),
                        'options': [('To execute loops.', 'Döngüleri çalıştırmak.'),
                                    ('To serve as a blueprint.', 'Bir taslak (blueprint) görevi görmek.'),
                                    ('To store only numbers.', 'Yalnızca sayıları saklamak.'),
                                    ('To replace functions.', 'Fonksiyonların yerini almak.')],
                        'answer': 1,
                        'reason': ('Classes act as templates defining data (attributes) and behavior '
                                   '(methods) for objects.',
                                   'Sınıflar, nesneler için veriyi (öznitelikler) ve davranışı (metotlar) '
                                   'tanımlayan şablonlar olarak çalışır.')},
                       {'title': ('02. Constructor', '02. Yapıcı Metot (Constructor)'),
                        'statement': ('Which special method is automatically executed when a new object is '
                                      'created?',
                                      'Yeni bir nesne oluşturulduğunda hangi özel metot otomatik olarak '
                                      'çalıştırılır?'),
                        'options': ['__str__()', '__init__()', '__call__()', '__newobject__()'],
                        'answer': 1,
                        'reason': ("The <code>__init__</code> method initializes the new object's state.",
                                   '<code>__init__</code> metodu, yeni nesnenin durumunu başlatır.')},
                       {'title': ("03. The 'self' Parameter", "03. 'self' Parametresi"),
                        'statement': ('What is the purpose of the self parameter inside instance methods?',
                                      'Örnek (instance) metotlarındaki self parametresinin amacı nedir?'),
                        'options': [('Refers to class', 'Sınıfa başvurur'),
                                    ('Represents instance', 'Örneği (instance) temsil eder'),
                                    ('Creates new', 'Yeni oluşturur'),
                                    ('Only in __init__', 'Yalnızca __init__ içinde')],
                        'answer': 1,
                        'reason': ('<code>self</code> provides a handle to the unique instance calling the '
                                   'method.',
                                   '<code>self</code>, metodu çağıran benzersiz örneğe erişim sağlar.')},
                       {'title': ('04. Inheritance', '04. Kalıtım (Inheritance)'),
                        'statement': ('Which statement about inheritance is correct?',
                                      'Kalıtımla ilgili hangi ifade doğrudur?'),
                        'options': [('No method reuse', 'Metot yeniden kullanımı yoktur'),
                                    ('Enables reuse', 'Yeniden kullanımı sağlar'),
                                    ('Private only', 'Yalnızca özel (private)'),
                                    ('Must redefine', 'Yeniden tanımlanmalıdır')],
                        'answer': 1,
                        'reason': ('Inheritance establishes an "is-a" relationship and promotes code reuse.',
                                   'Kalıtım bir "is-a" (bir tür) ilişkisi kurar ve kodun yeniden kullanımını '
                                   'teşvik eder.')},
                       {'title': ('05. Polymorphism', '05. Çok Biçimlilik (Polymorphism)'),
                        'statement': ('What is demonstrated when different classes implement their own '
                                      'version of the same method?',
                                      'Farklı sınıflar aynı metodun kendi sürümlerini uyguladığında hangi '
                                      'kavram gösterilmiş olur?'),
                        'options': [('Encapsulation', 'Kapsülleme'),
                                    ('Polymorphism', 'Çok biçimlilik'),
                                    ('Composition', 'Bileşim (Composition)'),
                                    ('Abstraction', 'Soyutlama')],
                        'answer': 1,
                        'reason': ('Polymorphism means "many forms"; it allows uniform interfaces for '
                                   'different behaviors.',
                                   'Çok biçimlilik (polymorphism) "birçok biçim" anlamına gelir; farklı '
                                   'davranışlar için ortak arayüzler kullanmayı sağlar.')},
                       {'title': ('06. Super Function', '06. Super Fonksiyonu'),
                        'statement': ('Why is super() commonly used in a child class?',
                                      'super() neden genellikle alt sınıfta kullanılır?'),
                        'options': [('Delete parent', 'Üst sınıfı silmek için'),
                                    ('Call parent methods', 'Üst sınıf metotlarını çağırmak için'),
                                    ('Multiple creation', 'Birden fazla nesne oluşturmak için'),
                                    ('Make private', 'Özel (private) yapmak için')],
                        'answer': 1,
                        'reason': ('<code>super()</code> delegates method calls to the parent class for '
                                   'extended logic.',
                                   '<code>super()</code>, genişletilmiş mantık için metot çağrılarını üst '
                                   'sınıfa devreder.')},
                       {'title': ('07. Encapsulation', '07. Kapsülleme (Encapsulation)'),
                        'statement': ('Which statement best describes encapsulation?',
                                      'Hangi ifade kapsüllemeyi en iyi tanımlar?'),
                        'options': [('Prevent methods', 'Metotları engellemek'),
                                    ('Data hiding', 'Veri gizleme'),
                                    ('Auto-subclass', 'Otomatik alt sınıf oluşturma'),
                                    ('Multiple inherit', 'Çoklu kalıtım')],
                        'answer': 1,
                        'reason': ("Encapsulation keeps an object's internal state safe from unauthorized "
                                   'external modification.',
                                   'Kapsülleme, bir nesnenin iç durumunu yetkisiz dış değişikliklerden '
                                   'korur.')},
                       {'title': ('08. String Rep', '08. String Gösterimi'),
                        'statement': ('What is the purpose of the __str__() method?',
                                      '__str__() metodunun amacı nedir?'),
                        'options': [('Create obj', 'Nesne oluşturmak'),
                                    ('Delete obj', 'Nesne silmek'),
                                    ('String repr', 'String gösterimi sağlamak'),
                                    ('Compare obj', 'Nesneleri karşılaştırmak')],
                        'answer': 2,
                        'reason': ('<code>__str__</code> provides the readable version of an object for '
                                   'users.',
                                   '<code>__str__</code>, bir nesnenin kullanıcılar için okunabilir halini '
                                   'sağlar.')},
                       {'title': ('09. Method Overriding', '09. Metot Ezme (Overriding)'),
                        'statement': ('What will be printed? <br><code>class Animal: def speak(self): '
                                      'print("Animal")<br>class Dog(Animal): def speak(self): '
                                      'print("Bark")<br>pet = Dog(); pet.speak()</code>',
                                      'Ne yazdırılır? <br><code>class Animal: def speak(self): '
                                      'print("Animal")<br>class Dog(Animal): def speak(self): '
                                      'print("Bark")<br>pet = Dog(); pet.speak()</code>'),
                        'options': ['Animal', 'Dog', 'Bark', ('Error', 'Hata')],
                        'answer': 2,
                        'reason': ('Method overriding allows the child class to provide a specific '
                                   'implementation of a parent method.',
                                   'Metot ezme (overriding), alt sınıfın üst sınıftaki bir metot için '
                                   'kendine özgü bir uygulama sunmasını sağlar.')},
                       {'title': ('10. Bonus: Private Attributes', '10. Bonus: Özel (Private) Öznitelikler'),
                        'statement': ('Which naming convention indicates a private attribute?',
                                      'Hangi isimlendirme kuralı özel (private) bir öznitelik belirtir?'),
                        'options': ['_value', '__value', 'value__', 'private(value)'],
                        'answer': 1,
                        'reason': ("Double underscore causes 'name mangling', helping restrict external "
                                   'access to class attributes.',
                                   "Çift alt çizgi 'isim karıştırmaya (name mangling)' neden olur ve sınıf "
                                   'özniteliklerine dışarıdan erişimi kısıtlamaya yardımcı olur.')}]},
 'file_handling': {'unit': ('23. File Handling Quiz', '23. Dosya İşlemleri Sınavı'),
                   'code_style': 'block',
                   'questions': [{'title': ('01. Read Mode', '01. Okuma Modu'),
                                  'statement': ('Which file mode opens for reading only and errors if '
                                                'missing?',
                                                'Hangi dosya modu dosyayı yalnızca okumak için açar ve dosya '
                                                'yoksa hata verir?'),
                                  'options': ['"w"', '"a"', '"r"', '"x"'],
                                  'answer': 2,
                                  'reason': ('"r" is the default and standard mode for opening existing '
                                             'files for reading.',
                                             '"r", var olan dosyaları okumak için açmanın varsayılan ve '
                                             'standart modudur.')},
                                 {'title': ('02. Append Mode', '02. Ekleme (Append) Modu'),
                                  'statement': ('Which mode preserves existing content and writes at the '
                                                'end?',
                                                'Hangi mod mevcut içeriği korur ve sonuna yazar?'),
                                  'options': ['"w"', '"a"', '"x"', '"r"'],
                                  'answer': 1,
                                  'reason': ('"a" (Append) mode ensures new data is added to the end without '
                                             'destroying existing data.',
                                             '"a" (Append) modu, mevcut veriyi bozmadan yeni verinin sona '
                                             'eklenmesini sağlar.')},
                                 {'title': ('03. Context Manager', '03. Bağlam Yöneticisi (Context Manager)'),
                                  'statement': ('What is the advantage of using the with statement?',
                                                'with deyimini kullanmanın avantajı nedir?'),
                                  'options': [('Speed', 'Hız'),
                                              ('Auto-close', 'Otomatik kapatma'),
                                              ('Encryption', 'Şifreleme'),
                                              ('Prevents errors', 'Hataları önler')],
                                  'answer': 1,
                                  'reason': ('The <code>with</code> context manager ensures file resources '
                                             'are freed properly, even if exceptions occur.',
                                             '<code>with</code> bağlam yöneticisi, istisnalar oluşsa bile '
                                             'dosya kaynaklarının düzgün şekilde serbest bırakılmasını '
                                             'sağlar.')},
                                 {'title': ('04. Reading Chars', '04. Karakter Okuma'),
                                  'statement': ('What does <code>file.read(5)</code> do?',
                                                '<code>file.read(5)</code> ne yapar?'),
                                  'options': [('Read 5 lines', '5 satır okur'),
                                              ('Read 5 bytes', '5 bayt okur'),
                                              ('Read 5 chars', '5 karakter okur'),
                                              ('Read all', 'Hepsini okur')],
                                  'answer': 2,
                                  'reason': ('In text mode, <code>read(size)</code> reads the specified '
                                             'number of characters.',
                                             'Metin modunda <code>read(size)</code>, belirtilen sayıda '
                                             'karakter okur.')},
                                 {'title': ('05. Write Mode', '05. Yazma Modu'),
                                  'statement': ('Which statement about "w" mode is correct?',
                                                '"w" modu ile ilgili hangi ifade doğrudur?'),
                                  'options': [('Appends', 'Sona ekler'),
                                              ('Deletes file', 'Dosyayı siler'),
                                              ('Overwrites', 'Üzerine yazar'),
                                              ('Only creates', 'Yalnızca oluşturur')],
                                  'answer': 2,
                                  'reason': ('"w" (Write) truncates the file content upon opening it.',
                                             '"w" (Write) modu, dosyayı açtığı anda içeriğini boşaltır.')},
                                 {'title': ('06. Exclusive Creation',
                                            '06. Özel Oluşturma (Exclusive Creation)'),
                                  'statement': ('Which mode creates a file but errors if it already exists?',
                                                'Hangi mod bir dosya oluşturur ama dosya zaten varsa hata '
                                                'verir?'),
                                  'options': ['"r"', '"a"', '"w"', '"x"'],
                                  'answer': 3,
                                  'reason': ('"x" is designed for exclusive creation to avoid accidentally '
                                             'overwriting existing data.',
                                             '"x", mevcut verinin yanlışlıkla üzerine yazılmasını önlemek '
                                             'için özel oluşturma amacıyla tasarlanmıştır.')},
                                 {'title': ('07. Line by Line', '07. Satır Satır Okuma'),
                                  'statement': ('Which method reads one line at a time?',
                                                'Hangi metot her seferinde bir satır okur?'),
                                  'options': ['read()', 'readline()', 'write()', 'append()'],
                                  'answer': 1,
                                  'reason': ('<code>readline()</code> reads until it encounters a newline '
                                             'character.',
                                             '<code>readline()</code> bir satır sonu karakteriyle '
                                             'karşılaşana kadar okur.')},
                                 {'title': ('08. Modern Best Practice', '08. Modern En İyi Uygulama'),
                                  'statement': ('Which is the recommended way to read a file?',
                                                'Bir dosyayı okumak için önerilen yol hangisidir?'),
                                  'options': [('No close', 'Kapatmadan'),
                                              ('Manual close', 'Elle kapatma'),
                                              ('With context manager', 'Bağlam yöneticisi (with) ile'),
                                              ('Inline', 'Satır içi')],
                                  'answer': 2,
                                  'reason': ('<code>with open(...)</code> is the safest way to ensure file '
                                             'resources are managed correctly.',
                                             '<code>with open(...)</code>, dosya kaynaklarının doğru '
                                             'yönetilmesini sağlamanın en güvenli yoludur.')},
                                 {'title': '09. Bonus: Close',
                                  'statement': ('Why call close() when not using with?',
                                                'with kullanmadığımızda neden close() çağrılır?'),
                                  'options': [('Delete', 'Silmek için'),
                                              ('Release & flush',
                                               'Kaynağı serbest bırakıp tamponu yazmak için'),
                                              ('Read-only', 'Yalnızca okunabilir yapmak için'),
                                              ('Rename', 'Yeniden adlandırmak için')],
                                  'answer': 1,
                                  'reason': ('<code>close()</code> forces the system to write buffered data '
                                             'to disk and frees the file descriptor.',
                                             '<code>close()</code>, sistemin tamponlanmış veriyi diske '
                                             'yazmasını sağlar ve dosya tanımlayıcısını serbest bırakır.')}]}}


def _pick(value, lang):
    """("en", "tr") çiftinden aktif dili seçer; düz metin iki dilde aynıdır."""
    if isinstance(value, (tuple, list)):
        en, tr = value
        return tr if (lang == "tr" and tr) else en
    return value


def get_quiz(quiz_id, lang="en"):
    """Quiz içeriğini seçili dilde, şablonun doğrudan kullanacağı düz metinlerle döndürür."""
    quiz = QUIZ_CONTENT.get(quiz_id)
    if quiz is None:
        return None
    return {
        "id": quiz_id,
        "unit": _pick(quiz["unit"], lang),
        "code_style": quiz.get("code_style", "block"),
        "questions": [
            {
                "title": _pick(q["title"], lang),
                "statement": _pick(q["statement"], lang),
                "options": [_pick(o, lang) for o in q["options"]],
                "answer": q["answer"],
                "reason": _pick(q["reason"], lang),
            }
            for q in quiz["questions"]
        ],
    }
