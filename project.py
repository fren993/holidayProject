#Frenyeli Perdomo
#12/17/25
#Descriotion:
#Olaf twin in the making, holiday propject 2025 python

import simplegui
import random
import math
message = "HAI"
# Handler to draw on canvas
def draw(canvas):
    canvas.draw_text(message, [50,112], 48, "Red")
    x = 600/2
    y = 400/2
    radius = 100
    #Background
    canvas.draw_polygon(([x-300,y-200],[x-300,y+200],[x,y],[x+300,y-200]), 5, "Pink", "Pink")
    canvas.draw_polygon(([x+300,y+200],[x-300,y+200],[x,y],[x+300,y-200]), 5, "Pink", "Pink")
    #sun
    def background(x,y):
        canvas.draw_circle((x+300,y-180),radius-50,5,"Orange", "Yellow")
        canvas.draw_line((x+280,y-175), (x+295,y-180), 12, "Orange")
        #floor
        canvas.draw_polygon( ((x-300,y+200),(x+300,y+200)), 20, "White" )
        #tree
        canvas.draw_polygon( ((x-220,y+80),(x-220,y+200)), 15,"Brown","Brown")
        canvas.draw_polygon( ((x-290,y+100),(x-200,y-170),(x-150,y+100)), 15, "Green", "Green")
        #canvas.draw_arc(center_point, radius, start_angle, end_angle, line_width, line_color)
        canvas.draw_arc([70, 80], 30, 0, 0.5*math.pi, 10, 'Orange')
        canvas.draw_circle((x-260,y+60),5,5,"Red", "Red")
        canvas.draw_circle((x-200,y-20),5,5,"Red", "Red")
        canvas.draw_circle((x-190,y+60),5,5,"Yellow", "Yellow")
        canvas.draw_circle((x-230,y-70),5,5,"Yellow", "Yellow")
        canvas.draw_circle((x-220,y+13),5,5,"Pink", "Pink")


    
    def snowman_head(x,y, radius):
        canvas.draw_circle([x,y-80], radius-50, 5, "White", "White")
        #nose
        canvas.draw_polygon( ((x,y-80),(x,y-80),(x+20,y-40)), 12,"Orange","Orange")
        
    def snowman_body(x,y, radius):
        canvas.draw_circle([x,y+25], radius-40, 5, "White", "White")
    def snowman_bottom(x,y,radius):
        canvas.draw_circle((x,y+130), radius-20, 5, "White", "White")
    def snowman_parts(x,y):
        #Lef eye
        canvas.draw_circle((x-20,y-80), 1, 5, "Black", "Black")
        #right eye
        canvas.draw_circle((x+20,y-80), 1, 5, "Black", "Black")
        #left arm
        canvas.draw_line((x-100,y+50), (x-40,y-10), 6, "Black" )
        #right arm
        canvas.draw_line((x+100,y-50), (x+40,y+10), 6, "Black" )
        #buttons
        canvas.draw_circle((x,y),radius-99, 10,"Green","Green")
        canvas.draw_circle((x,y+40),radius-99, 10,"Red","Red")
        canvas.draw_circle((x,y+80),radius-99, 10,"Green","Green")
        canvas.draw_circle((x,y+120),radius-98, 10,"Yellow","Yellow")
        canvas.draw_circle((x,y+160),radius-96, 10,"Red","Red")
        #hat
        canvas.draw_polygon(((x-50,y-100),(x+50,y-100),(x+50,y-120),(x-50,y-120)),10,"Black", "Black")
        canvas.draw_polygon(((x-30,y-120),(x+30,y-100),(x+30,y-170),(x-30,y-180)),10,"Black", "Black")
    background(x,y)
    snowman_head(x,y,radius)
    snowman_body(x,y,radius)
    snowman_bottom(x,y,radius)
    snowman_parts(x,y)
# Create a frame and assign callbacks to event handlers
frame = simplegui.create_frame("Snowman A.K.A OLAF", 600, 400)
frame.set_draw_handler(draw)

# Start the frame animation
frame.start()
