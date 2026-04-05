# Top part of distance table needs to include every node, not just neighbours
# When new node (A) is added, its distance table should all be INF except local links, and other routers to new router (A) should be INF
# Store newly added routers in a list, check against list, and skip the routers in it at the start of t=3.

"""
Router class
  string name
  Dictionary neighbours: key = router, value (int) = cost
  Dictionary distance table: key (tuple) = (destination, via), value (int) = cost

"""

"""
Intialise tables (method of router, called by all routers once to get the initial table)
  arguments: (router that calls the function, list of all nodes)

  Loop over each node in list, and check neighbours dictionary to see if there is a local link
  if there is, get value and update distance table dictionary using value, else put infinity

"""

"""
Send distance table (method of router)
  returns distance table
"""

"""
Update distance table (method of router, called when local link change or message from neighbour)
  arguments: (list of all neighbour router name, list of all neighbour router distance table)

  loop through all of the distance table values and perform the calculation and update the distance table

  (probably need a variable to indicate that an update occured)
"""

"""
Apply updates (function to apply updates from input e.g. change local link)
  arguments: (router list, update line input)
  
  Checks if only "END" is present
    returns since there are no lines

  use first input of line to get the router, second for neighbour, and third for value
  updates neighbours dictionary

  if new router is discovered that's not in the set list, initialise router (and its distance table???)
"""

"""
Send distance table (method of router)
  returns distance table
"""

"""
Take Input
  takes the lines from input file and stores them in variables, each section having their own variable.
"""


# possible idea, store changes in another copy