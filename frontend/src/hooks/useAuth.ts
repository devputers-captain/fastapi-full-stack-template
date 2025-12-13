import { useEffect, useState } from "react"

interface User {
  id: number
  email: string
  full_name: string | null
  is_active: boolean
  is_superuser: boolean
}

export function useAuth() {
  const [user, setUser] = useState<User | null>(null)
  const [isAuthenticated, setIsAuthenticated] = useState(false)
  const [isLoading, setIsLoading] = useState(true)
  const [token, setToken] = useState<string | null>(localStorage.getItem("token"))

  useEffect(() => {
    if (token) {
      // Validate token and fetch user data
      fetchUserData(token)
    } else {
      setIsLoading(false)
    }
  }, [token])

  const fetchUserData = async (authToken: string) => {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/login/test-token`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${authToken}`,
        },
      })

      if (response.ok) {
        const userData = await response.json()
        setUser(userData)
        setIsAuthenticated(true)
      } else {
        logout()
      }
    } catch (error) {
      console.error("Error fetching user data:", error)
      logout()
    } finally {
      setIsLoading(false)
    }
  }

  const login = async (email: string, password: string) => {
    const formData = new FormData()
    formData.append("username", email)
    formData.append("password", password)

    const response = await fetch(`${import.meta.env.VITE_API_URL}/login/access-token`, {
      method: "POST",
      body: formData,
    })

    if (!response.ok) {
      throw new Error("Login failed")
    }

    const data = await response.json()
    const accessToken = data.access_token

    localStorage.setItem("token", accessToken)
    setToken(accessToken)
    await fetchUserData(accessToken)

    return data
  }

  const logout = () => {
    localStorage.removeItem("token")
    setToken(null)
    setUser(null)
    setIsAuthenticated(false)
  }

  const signup = async (email: string, password: string, full_name?: string) => {
    const response = await fetch(`${import.meta.env.VITE_API_URL}/users/signup`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ email, password, full_name }),
    })

    if (!response.ok) {
      throw new Error("Signup failed")
    }

    return response.json()
  }

  return {
    user,
    isAuthenticated,
    isLoading,
    token,
    login,
    logout,
    signup,
  }
}
