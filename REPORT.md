TASK-1:
![rqt graph](media/Screenshot%20from%202026-12-13%2010-17-46.png)


TASK-3:

C1) ![drawing](media/C1drawing.jpeg)
Explanation: The executor can handle only one task at a time. When its running the callback- on_set_mode(), the executor is completely occupied by it, so when it is asked to process a service response from self_check, it is not able to, because on_set_mode hasnt ended yet, but for that to end, it has to process the service response. Hence it gets locked, and gets stuck.

To solve this, instead of a health_check service, I replaced it with a topic, so the mode_server gets a bool value every 0.1 seconds, and then the on_set_mode callback takes action based on the last received bool value. However, the information received is slightly stale in this method.
