from objects.resource import Resource

class Rock(Resource):
    def __init__(self,x,y,width,height,colour,terrain,drops):
        super().__init__(x,y,width,height,colour,terrain,drops)