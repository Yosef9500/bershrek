from slides import secs
from random import randint

class Userr:
    def __init__(self, firstName, lastName, username,
                 id,selected, unselected, slides,slide):
        self.firstName=firstName
        self.lastName=lastName
        self.username=username
        self.id=id
        self.selected=selected
        self.unselected=unselected
        self.slides=slides
        self.slide=slide


    def sliding(self):
        for section in self.selected:
            self.slides += secs[section]

    def takingSlide(self):
        if len(self.slides) > 1:

            rand = randint(0, (len(self.slides) -1))
            theSlide = self.slides.pop(rand)
            self.slide = theSlide
            return(theSlide)

        elif len(self.slides) ==1:
            theSlide = self.slides.pop()
            self.slide = theSlide
            return(theSlide)
        else:
            return None



usersDict = {}
