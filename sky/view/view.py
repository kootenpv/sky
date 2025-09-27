import tornado.web
import tornado.autoreload
import tornado
import os
import json
from sky.psychonaut import get_substance_data

class MainHandler(tornado.web.RequestHandler):
    def get(self):
        self.render('page_template.html')

class SubstanceApiHandler(tornado.web.RequestHandler):
    async def post(self):
        try:
            data = json.loads(self.request.body)
            substance_name = data.get('substance', '')
        except json.JSONDecodeError:
            self.set_status(400)
            self.write({'error': 'Invalid JSON'})
            return

        if not substance_name:
            self.set_status(400)
            self.write({'error': 'Substance name is required'})
            return

        substance_data = await get_substance_data(substance_name)

        if substance_data:
            self.write(json.dumps({'substances': substance_data}))
        else:
            self.set_status(404)
            self.write({'error': 'Substance not found'})

settings = {
    'template_path': os.path.join(os.path.dirname(__file__), 'templates'),
    'static_path': os.path.join(os.path.dirname(__file__), 'static')
}

def main(host='127.0.0.1', port=7900):
    application = tornado.web.Application([
        (r"/", MainHandler),
        (r"/api/substance", SubstanceApiHandler),
    ], **settings)

    application.listen(int(port), host)
    ioloop = tornado.ioloop.IOLoop.current()
    print(f'Serving skyViewer at "{host}:{port}" from file: {__file__}')
    ioloop.start()

if __name__ == '__main__':
    main()