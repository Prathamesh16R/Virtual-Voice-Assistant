from os import system, listdir


cookie=f'1hovxZh3udXhtbMMkfeEnemSWtR4X9py9uESZ7nQ2mhfCg0TGvf_Rvcf1mYIwOM1ur9EYqKZTCMYcx4rgUqMINUB0U1mRc-uVdV9wsjHKn4Eo7xC52vgr9lOik2ooYsqb631izZ3hdVDrb4HTmbqyveRXIsuK5sik4oHS73VZOpWEdxPFDokk5bCaPhSER-Br70FKLecxVNeKeLbh7e8CEw'

def Generate_Image(prompt):
    
    system('python -m BingImageCreator --prompt "{prompt}" -U "{cookie}"')
    return listdir('output')

Generate_Image('a horse and a dog')


 