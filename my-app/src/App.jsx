import { useState } from 'react'
import './App.css'

function App() {
  const [image, setImage] = useState(null)
  const [preview, setPreview] = useState(null)
  const [result, setResult] = useState(null)

  const handleUpload = (e) => {
    const file = e.target.files[0]
    if (file) {
      setImage(file)
      setPreview(URL.createObjectURL(file))
    }
  }
      const handleClassify = async () => {
        const formData = new FormData()
      formData.append("image", image)

      const res = await fetch("http://127.0.0.1:5000/classify", {
        method: "POST",
        body: formData
      })
      const data = await res.json()
      setResult(data) 
      
    }

  return (
    <>
      <div className="bg-blue-300 py-6">
        <h1 className="text-4xl font-bold">BeeNet</h1>
      </div>

      <section>
        <div className="flex justify-center mt-24">
          <h1 className="text-white text-6xl flex gap-4">
            Is this a <span className="text-yellow-300">Honey Bee</span> or a <span className="text-yellow-600">Bumble Bee</span>?
          </h1>
        </div>
        <h1 className="text-white text-3xl mt-24 flex justify-center">Please upload a clear photo</h1>
      </section>

      <section className="flex flex-col items-center mt-10 gap-6">
        {/* Upload Box */}
        <label className="w-80 h-80 bg-white rounded-xl border-4 border-dashed border-gray-400 flex flex-col items-center justify-center cursor-pointer hover:border-blue-400 transition">
          {preview ? (
            <img src={preview} alt="Uploaded bee" className="w-full h-full object-cover rounded-xl" />
          ) : (
            <>
            
              <span className="text-gray-500 mt-2">Click to upload</span>
            </>
          )}
          <input type="file" accept="image/*" className="hidden" onChange={handleUpload} />
        </label>

   
        {image && (
          <button onClick={handleClassify} className="bg-green-300 hover:bg-blue-500 text-white text-xl  px-8 py-3 rounded-xl transition">Analyse</button>
        )}
        {result && (
        <div className="text-white text-2xl mt-4">
        It's a <span className={result.label === "honeybee" ? "text-yellow-300 font-bold" : "text-yellow-600 font-bold"}>
          {result.label}
        </span> — {result.confidence}% confident!
      </div>
      )}
      </section>
    </>
  )
}

export default App