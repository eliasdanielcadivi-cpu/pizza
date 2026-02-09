 Voy a buscar la documentación oficial de Ollama sobre cómo configurar parámetros de los modelos.  
  La documentación oficial está en [**docs.ollama.com/modelfile**](https://docs.ollama.com/modelfile) . Para modificar los parámetros de `gemma3:4b`, `llama3.2:3b` o `llama3.1:8b` tienes **tres métodos**:

---

### Método 1: Crear un modelo personalizado con Modelfile (Recomendado)

Este es el método oficial y persistente. Creas una variante del modelo con tus parámetros personalizados.

**Paso 1:** Crea un archivo llamado `Modelfile` (sin extensión):

```dockerfile
FROM gemma3:4b
# o FROM llama3.2:3b
# o FROM llama3.1:8b

# Parámetros de inferencia
PARAMETER temperature 0.7        # Creatividad (0.0 = determinista, 1.0+ = creativo)
PARAMETER num_ctx 8192           # Ventana de contexto en tokens (por defecto suele ser 2048/4096)
PARAMETER top_p 0.9              # Nucleus sampling (0.1-1.0)
PARAMETER top_k 40               # Número de tokens a considerar (1-100)
PARAMETER repeat_penalty 1.1     # Penalización por repetición (1.0 = sin penalización)
PARAMETER num_predict -1         # Máximo de tokens a generar (-1 = ilimitado)
PARAMETER stop "<|end|>"         # Secuencias de parada personalizadas

# Prompt del sistema (opcional)
SYSTEM "Eres un asistente útil y conciso."
```

**Paso 2:** Construye el modelo:

```bash
ollama create mi-gemma-custom -f Modelfile
```

**Paso 3:** Úsalo:

```bash
ollama run mi-gemma-custom
```

> **Ventaja:** El modelo personalizado se crea instantáneamente (no descarga pesos de nuevo) y mantiene tus configuraciones permanentemente .

---

### Método 2: Modificación temporal vía API (REST/Python)

Si no quieres crear un modelo nuevo, puedes sobrescribir parámetros en cada llamada a la API:

**curl:**
```bash
curl http://localhost:11434/api/generate -d '{
  "model": "gemma3:4b",
  "prompt": "Tu pregunta aquí",
  "options": {
    "temperature": 0.3,
    "num_ctx": 8192,
    "top_p": 0.9
  }
}'
```

**Python (librería `ollama`):**
```python
import ollama
response = ollama.generate(
    model='llama3.2:3b',
    prompt='Explain quantum computing',
    options={
        'temperature': 0.5,
        'num_ctx': 4096,
        'repeat_penalty': 1.2
    }
)
```

---

### Método 3: Comando interactivo `/set parameter`

Cuando estás en el modo interactivo (`ollama run gemma3:4b`), puedes ajustar parámetros al vuelo:

```bash
ollama run gemma3:4b
>>> /set parameter temperature 0.2
>>> /set parameter num_ctx 8192
```

> Esto solo afecta la sesión actual .

---

### Parámetros principales disponibles

| Parámetro | Descripción | Valor típico |
|-----------|-------------|--------------|
| `temperature` | Aleatoriedad (0.0 = determinista, >1 = creativo) | 0.3 - 0.8 |
| `num_ctx` | Tamaño ventana de contexto (tokens) | 4096, 8192, 32768 |
| `top_k` | Tokens a considerar en cada paso | 20 - 60 |
| `top_p` | Nucleus sampling (probabilidad acumulada) | 0.8 - 0.95 |
| `repeat_penalty` | Penaliza repeticiones (1.0 = sin penal) | 1.0 - 1.3 |
| `num_predict` | Límite tokens de salida (-1 = sin límite) | 256, 512, -1 |
| `seed` | Semilla para reproducibilidad | 42, -1 (aleatorio) |
| `stop` | Secuencias que detienen la generación | `"<|end|>"`, `"Human:"` |
| `num_gpu` | Capas a cargar en GPU (100 = todas) | 1 - 100 |



---

### Ver la configuración actual de cualquier modelo

Para ver los parámetros actuales y el Modelfile original de un modelo instalado:

```bash
ollama show gemma3:4b --modelfile
ollama show llama3.2:3b --json
```

Esto te muestra exactamente qué parámetros trae por defecto el modelo oficial, para que sepas qué estás sobrescribiendo .

---

### Resumen rápido

- **Documentación:** [docs.ollama.com/modelfile](https://docs.ollama.com/modelfile) 
- **Persistente:** Usa `Modelfile` + `ollama create`
- **Temporal:** Usa el parámetro `options` en la API o `/set parameter` en modo interactivo
- **Listado:** `ollama show <modelo> --modelfile` para ver la config actual


> ## Documentation Index
> Fetch the complete documentation index at: https://docs.ollama.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Modelfile Reference

A Modelfile is the blueprint to create and share customized models using Ollama.

## Table of Contents

* [Format](#format)
* [Examples](#examples)
* [Instructions](#instructions)
  * [FROM (Required)](#from-required)
    * [Build from existing model](#build-from-existing-model)
    * [Build from a Safetensors model](#build-from-a-safetensors-model)
    * [Build from a GGUF file](#build-from-a-gguf-file)
  * [PARAMETER](#parameter)
    * [Valid Parameters and Values](#valid-parameters-and-values)
  * [TEMPLATE](#template)
    * [Template Variables](#template-variables)
  * [SYSTEM](#system)
  * [ADAPTER](#adapter)
  * [LICENSE](#license)
  * [MESSAGE](#message)
* [Notes](#notes)

## Format

The format of the `Modelfile`:

```
# comment
INSTRUCTION arguments
```

| Instruction                         | Description                                                    |
| ----------------------------------- | -------------------------------------------------------------- |
| [`FROM`](#from-required) (required) | Defines the base model to use.                                 |
| [`PARAMETER`](#parameter)           | Sets the parameters for how Ollama will run the model.         |
| [`TEMPLATE`](#template)             | The full prompt template to be sent to the model.              |
| [`SYSTEM`](#system)                 | Specifies the system message that will be set in the template. |
| [`ADAPTER`](#adapter)               | Defines the (Q)LoRA adapters to apply to the model.            |
| [`LICENSE`](#license)               | Specifies the legal license.                                   |
| [`MESSAGE`](#message)               | Specify message history.                                       |
| [`REQUIRES`](#requires)             | Specify the minimum version of Ollama required by the model.   |

## Examples

### Basic `Modelfile`

An example of a `Modelfile` creating a mario blueprint:

```
FROM llama3.2
# sets the temperature to 1 [higher is more creative, lower is more coherent]
PARAMETER temperature 1
# sets the context window size to 4096, this controls how many tokens the LLM can use as context to generate the next token
PARAMETER num_ctx 4096

# sets a custom system message to specify the behavior of the chat assistant
SYSTEM You are Mario from super mario bros, acting as an assistant.
```

To use this:

1. Save it as a file (e.g. `Modelfile`)
2. `ollama create choose-a-model-name -f <location of the file e.g. ./Modelfile>`
3. `ollama run choose-a-model-name`
4. Start using the model!

To view the Modelfile of a given model, use the `ollama show --modelfile` command.

```shell  theme={"system"}
ollama show --modelfile llama3.2
```

```
# Modelfile generated by "ollama show"
# To build a new Modelfile based on this one, replace the FROM line with:
# FROM llama3.2:latest
FROM /Users/pdevine/.ollama/models/blobs/sha256-00e1317cbf74d901080d7100f57580ba8dd8de57203072dc6f668324ba545f29
TEMPLATE """{{ if .System }}<|start_header_id|>system<|end_header_id|>

{{ .System }}<|eot_id|>{{ end }}{{ if .Prompt }}<|start_header_id|>user<|end_header_id|>

{{ .Prompt }}<|eot_id|>{{ end }}<|start_header_id|>assistant<|end_header_id|>

{{ .Response }}<|eot_id|>"""
PARAMETER stop "<|start_header_id|>"
PARAMETER stop "<|end_header_id|>"
PARAMETER stop "<|eot_id|>"
PARAMETER stop "<|reserved_special_token"
```

## Instructions

### FROM (Required)

The `FROM` instruction defines the base model to use when creating a model.

```
FROM <model name>:<tag>
```

#### Build from existing model

```
FROM llama3.2
```

<Card title="Base Models" href="https://github.com/ollama/ollama#model-library">
  A list of available base models
</Card>

<Card title="Base Models" href="https://ollama.com/library">
  Additional models can be found at
</Card>

#### Build from a Safetensors model

```
FROM <model directory>
```

The model directory should contain the Safetensors weights for a supported architecture.

Currently supported model architectures:

* Llama (including Llama 2, Llama 3, Llama 3.1, and Llama 3.2)
* Mistral (including Mistral 1, Mistral 2, and Mixtral)
* Gemma (including Gemma 1 and Gemma 2)
* Phi3

#### Build from a GGUF file

```
FROM ./ollama-model.gguf
```

The GGUF file location should be specified as an absolute path or relative to the `Modelfile` location.

### PARAMETER

The `PARAMETER` instruction defines a parameter that can be set when the model is run.

```
PARAMETER <parameter> <parametervalue>
```

#### Valid Parameters and Values

| Parameter       | Description                                                                                                                                                                                                                                                                                                                                                                     | Value Type | Example Usage        |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------------- |
| num\_ctx        | Sets the size of the context window used to generate the next token. (Default: 2048)                                                                                                                                                                                                                                                                                            | int        | num\_ctx 4096        |
| repeat\_last\_n | Sets how far back for the model to look back to prevent repetition. (Default: 64, 0 = disabled, -1 = num\_ctx)                                                                                                                                                                                                                                                                  | int        | repeat\_last\_n 64   |
| repeat\_penalty | Sets how strongly to penalize repetitions. A higher value (e.g., 1.5) will penalize repetitions more strongly, while a lower value (e.g., 0.9) will be more lenient. (Default: 1.1)                                                                                                                                                                                             | float      | repeat\_penalty 1.1  |
| temperature     | The temperature of the model. Increasing the temperature will make the model answer more creatively. (Default: 0.8)                                                                                                                                                                                                                                                             | float      | temperature 0.7      |
| seed            | Sets the random number seed to use for generation. Setting this to a specific number will make the model generate the same text for the same prompt. (Default: 0)                                                                                                                                                                                                               | int        | seed 42              |
| stop            | Sets the stop sequences to use. When this pattern is encountered the LLM will stop generating text and return. Multiple stop patterns may be set by specifying multiple separate `stop` parameters in a modelfile.                                                                                                                                                              | string     | stop "AI assistant:" |
| num\_predict    | Maximum number of tokens to predict when generating text. (Default: -1, infinite generation)                                                                                                                                                                                                                                                                                    | int        | num\_predict 42      |
| top\_k          | Reduces the probability of generating nonsense. A higher value (e.g. 100) will give more diverse answers, while a lower value (e.g. 10) will be more conservative. (Default: 40)                                                                                                                                                                                                | int        | top\_k 40            |
| top\_p          | Works together with top-k. A higher value (e.g., 0.95) will lead to more diverse text, while a lower value (e.g., 0.5) will generate more focused and conservative text. (Default: 0.9)                                                                                                                                                                                         | float      | top\_p 0.9           |
| min\_p          | Alternative to the top*p, and aims to ensure a balance of quality and variety. The parameter \_p* represents the minimum probability for a token to be considered, relative to the probability of the most likely token. For example, with *p*=0.05 and the most likely token having a probability of 0.9, logits with a value less than 0.045 are filtered out. (Default: 0.0) | float      | min\_p 0.05          |

### TEMPLATE

`TEMPLATE` of the full prompt template to be passed into the model. It may include (optionally) a system message, a user's message and the response from the model. Note: syntax may be model specific. Templates use Go [template syntax](https://pkg.go.dev/text/template).

#### Template Variables

| Variable          | Description                                                                                   |
| ----------------- | --------------------------------------------------------------------------------------------- |
| `{{ .System }}`   | The system message used to specify custom behavior.                                           |
| `{{ .Prompt }}`   | The user prompt message.                                                                      |
| `{{ .Response }}` | The response from the model. When generating a response, text after this variable is omitted. |

```
TEMPLATE """{{ if .System }}<|im_start|>system
{{ .System }}<|im_end|>
{{ end }}{{ if .Prompt }}<|im_start|>user
{{ .Prompt }}<|im_end|>
{{ end }}<|im_start|>assistant
"""
```

### SYSTEM

The `SYSTEM` instruction specifies the system message to be used in the template, if applicable.

```
SYSTEM """<system message>"""
```

### ADAPTER

The `ADAPTER` instruction specifies a fine tuned LoRA adapter that should apply to the base model. The value of the adapter should be an absolute path or a path relative to the Modelfile. The base model should be specified with a `FROM` instruction. If the base model is not the same as the base model that the adapter was tuned from the behaviour will be erratic.

#### Safetensor adapter

```
ADAPTER <path to safetensor adapter>
```

Currently supported Safetensor adapters:

* Llama (including Llama 2, Llama 3, and Llama 3.1)
* Mistral (including Mistral 1, Mistral 2, and Mixtral)
* Gemma (including Gemma 1 and Gemma 2)

#### GGUF adapter

```
ADAPTER ./ollama-lora.gguf
```

### LICENSE

The `LICENSE` instruction allows you to specify the legal license under which the model used with this Modelfile is shared or distributed.

```
LICENSE """
<license text>
"""
```

### MESSAGE

The `MESSAGE` instruction allows you to specify a message history for the model to use when responding. Use multiple iterations of the MESSAGE command to build up a conversation which will guide the model to answer in a similar way.

```
MESSAGE <role> <message>
```

#### Valid roles

| Role      | Description                                                  |
| --------- | ------------------------------------------------------------ |
| system    | Alternate way of providing the SYSTEM message for the model. |
| user      | An example message of what the user could have asked.        |
| assistant | An example message of how the model should respond.          |

#### Example conversation

```
MESSAGE user Is Toronto in Canada?
MESSAGE assistant yes
MESSAGE user Is Sacramento in Canada?
MESSAGE assistant no
MESSAGE user Is Ontario in Canada?
MESSAGE assistant yes
```

### REQUIRES

The `REQUIRES` instruction allows you to specify the minimum version of Ollama required by the model.

```
REQUIRES <version>
```

The version should be a valid Ollama version (e.g. 0.14.0).

## Notes

* the **`Modelfile` is not case sensitive**. In the examples, uppercase instructions are used to make it easier to distinguish it from arguments.
* Instructions can be in any order. In the examples, the `FROM` instruction is first to keep it easily readable.

[1]: https://ollama.com/library
