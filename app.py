# from transformers import pipeline
 
# def main():
#     generator = pipeline('text-generation', model='gpt2')
#     prompt = "Hello from my local GPT-2 model!"
#     outputs = generator(prompt, max_length=50)
#     print(outputs[0]['generated_text'])
 
# if __name__ == "__main__":
#     main()

from transformers import pipeline
 
def main():
    print("Starting local GPT-2 Text Generation App!")
    generator = pipeline('text-generation', model='gpt2')
 
    while True:
        prompt = input("\nEnter prompt (or type 'exit' to quit): ")
        if prompt.lower() == 'exit':
            print("Exiting program. Goodbye!")
            break
 
        max_len_input = input("Enter max length (default 50): ")
        max_length = int(max_len_input) if max_len_input.strip().isdigit() else 50
 
        temperature_input = input("Enter temperature (default 0.7): ")
        try:
            temperature = float(temperature_input)
        except ValueError:
            temperature = 0.7
 
        print("\nGenerating text...\n")
        outputs = generator(prompt, max_length=max_length, temperature=temperature, top_k=50, top_p=0.95, num_return_sequences=1)
        print(outputs[0]['generated_text'])
 
if __name__ == "__main__":
    main()
 