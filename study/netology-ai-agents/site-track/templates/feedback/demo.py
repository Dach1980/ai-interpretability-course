from jinja2 import Environment, FileSystemLoader, StrictUndefined
from pathlib import Path
root=Path(__file__).parent
env=Environment(loader=FileSystemLoader(root),autoescape=True,undefined=StrictUndefined)
for ok in (True,False):
    key='pass' if ok else 'revise'
    task='Маршрутизация обращений в n8n'
    url='https://example.org/'
    data=dict(student='Алексей',teacher='Анна Смирнова',course='Инженерия ИИ-агентов',module='Автоматизация обращений',group='DCH-07',dates='8–21 декабря',support_url=url+'support',course_url=url+'course',task=task,accepted=ok,decision='Работа зачтена' if ok else 'Нужна доработка',action='Открыть работу' if ok else 'Исправить работу',work_url=url+'work',finding='Вы разделили три обращения по смыслу. У каждой строки в таблице сохранились исходный вопрос, категория и краткий ответ модели.' if ok else 'Категории определены верно. В таблице у всех трёх строк сохранился текст первого обращения.',advice='Передайте неизвестную категорию и проверьте, что обращение попадёт в Invalid. Пересдавать работу не нужно.' if ok else 'Свяжите поле message с текущим элементом Messages. Повторите запуск на пустом листе и приложите снимок трёх разных строк.',complete=ok,passed=2 if ok else 1,total=2,next_title='Следующий модуль' if ok else 'Вернуться к заданию',next_url=url+('next' if ok else 'work'),pdf_url=url+'certificate.pdf' if ok else None,share_url=None)
    data['units']=[dict(title='01 · Данные и память',lessons=[dict(name='Карта доступа к данным',kind='Практика',minutes=90,status='Зачтено',review=url+'review/1')]),dict(title='02 · Действия агента',lessons=[dict(name=task,kind='Практика',minutes=240,status=data['decision'],review=url+'review/2')])]
    for kind in ('review','module'):
        (root/f'{kind}-{key}.html').write_text(env.get_template(kind+'.html').render(**data),encoding='utf8')
