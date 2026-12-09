-- Core Lean source. rfl reduces both compositions to the same ordered pair.
def leftStep (f : α → α) (s : α × β) : α × β := (f s.1, s.2)
def rightStep (g : β → β) (s : α × β) : α × β := (s.1, g s.2)
theorem independentSteps (f : α → α) (g : β → β) (s : α × β) :
    rightStep g (leftStep f s) = leftStep f (rightStep g s) := rfl
