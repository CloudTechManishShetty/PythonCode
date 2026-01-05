from abc import ABC, abstractmethod
from threading import Thread
from queue import Queue
from PIL import Image, ImageFilter

# -------------------------------
# Abstract Base Class
# -------------------------------
class ImageTask(ABC):
    @abstractmethod
    def process(self, data):
        pass


# -------------------------------
# Resize Task
# -------------------------------
class ResizeTask(ImageTask):
    def process(self, image):
        print("Resizing image...")
        return image.resize((300, 300))


# -------------------------------
# Filter Task
# -------------------------------
class FilterTask(ImageTask):
    def process(self, image):
        print("Applying filter...")
        return image.filter(ImageFilter.BLUR)


# -------------------------------
# Save Task
# -------------------------------
class SaveTask(ImageTask):
    def process(self, image):
        print("Saving image...")
        image.save("output.jpg")
        print("Image saved as output.jpg")


# -------------------------------
# Worker Thread Function
# -------------------------------
def task_worker(task, input_queue, output_queue=None):
    data = input_queue.get()
    result = task.process(data)

    if output_queue:
        output_queue.put(result)

    input_queue.task_done()


# -------------------------------
# Main Execution
# -------------------------------
if __name__ == "__main__":
    # Load input image
    input_image = Image.open("input.jpg")

    # Queues for synchronization
    resize_queue = Queue()
    filter_queue = Queue()
    save_queue = Queue()

    # Put initial image into first queue
    resize_queue.put(input_image)

    # Create task objects
    resize_task = ResizeTask()
    filter_task = FilterTask()
    save_task = SaveTask()

    # Create threads
    t1 = Thread(target=task_worker, args=(resize_task, resize_queue, filter_queue))
    t2 = Thread(target=task_worker, args=(filter_task, filter_queue, save_queue))
    t3 = Thread(target=task_worker, args=(save_task, save_queue))

    # Start threads
    t1.start()
    t2.start()
    t3.start()

    # Wait for completion
    t1.join()
    t2.join()
    t3.join()

    print("Image Processing Pipeline Completed.")
