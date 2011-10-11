Passing data thru system sockets.

Load, initialize and start socket server.


from com import socket_talk
s = socket_talk.setup()
s.server()
Then pass data from a client

from com import socket_talk
s = socket_talk.setup()
s.client('pass this string')
going back to the original constructed server instance we can retrieve the data passed by the client


s.retrieve()
print(s.output)
Passing a data array.

from numpy import *
data = random.randn(3)
s.client(data)
s.retrieve()
import struct
struct.unpack_from("ddd",s.output)