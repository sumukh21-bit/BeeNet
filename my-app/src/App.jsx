import { useState } from 'react'

import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>

       <div class="bg-blue-300 py-6">
        <h1 class="text-4xl  text-weight-bold">BeeNet</h1>
      

       </div>

        <section>
          <div class="flex justify-center mt-[6rem]">
            <h1 class="text-blue-100 text-6xl flex justify-center flex gap-4">Is this <h1 class="text-yellow-300"> HoneyBee</h1> or <h1 class="text-yellow-600"> Bumblee Bee</h1>?</h1>
           
          </div>
           <h1 class="text-white text-3xl mt-[6rem] flex justify-center">Please upload a clear photo</h1>
        </section>

        <section>
          <div class="w-100 h-100 bg-white  border-round-xl">

          </div>
        </section>
        
  
   


       
    </>
  )
}

export default App
