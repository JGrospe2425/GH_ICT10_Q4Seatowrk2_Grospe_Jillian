from pyscript import display, document

def information(e):
    class Classmates:
        def __init__(self, name, section, favorite_subject):
            self.name = name
            self.section = section
            self.favorite_subject = favorite_subject

    # Classmate List
    class1 = Classmates('Padojinog', 'Sapphire', 'Social Studies')
    class2 = Classmates('Grospe', 'Topaz', 'Math')
    class3 = Classmates('Aseo', 'Ruby', 'Science')
    class4 = Classmates('Mergal', 'Sapphire', 'Math')
    class5 = Classmates('Cabatingan', 'Ruby', 'English')

    display(f"{class1.name} is in {class1.section} and their favorite subject is {class1.favorite_subject}.", target='output')
    display(f"{class2.name} is in {class2.section} and their favorite subject is {class2.favorite_subject}.", target='output')
    display(f"{class3.name} is in {class3.section} and their favorite subject is {class3.favorite_subject}.", target='output')
    display(f"{class4.name} is in {class4.section} and their favorite subject is {class4.favorite_subject}.", target='output')
    display(f"{class5.name} is in {class5.section} and their favorite subject is {class5.favorite_subject}.", target='output')


def insert_classmate(e):
    document.getElementById('output').innerHTML = ''

    name = document.getElementById('name').value
    section = document.getElementById('section').value
    favorite_subject = document.getElementById('subject').value

    display(f'{name} is in {section} and their favorite subject is {favorite_subject}.', target='output')

